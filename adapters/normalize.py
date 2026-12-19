"""Read JSONL envelopes on stdin. Emit minimal ai1 events, never the wrapped payload."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / 'intelligence/indicators.csv').open(encoding='utf-8',newline='') as fh:
    HUNT = {(r['type'],r['value']) for r in csv.DictReader(fh) if r['match_policy']=='hunt'}

def digest(obj):
    """Local comparison only. Both sides must use this identical serialization."""
    return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,
        allow_nan=False,separators=(',',':')).encode('utf-8')).hexdigest()

def check(condition):
    if not condition:
        raise ValueError('Invalid record')

def key(value):
    check(isinstance(value,str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:/@-]{0,159}',value))
    return value

def emit(x):
    source=key(x['source'])
    base=dict(ai_org=key(x['org']),ai_actor=key(x['actor']),ai_source=source,ai_schema='ai1',
              ai_ts=x['ts'])
    check(type(x['ts']) is int and x['ts']>0)
    if 'run' in x:
        base['ai_run']=key(x['run'])
    d=x['data']
    check(isinstance(d,dict))
    eid=key(x['id'])
    check(len(eid)<=120)
    def row(action,result,part='main',**extras):
        # Stable source-scoped IDs. No content, commands or secrets pass through.
        event_id=digest([source,base['ai_org'],eid,part])
        return dict(**base,ai_event_id=event_id,ai_ref=eid,ai_action=action,ai_result=result,
                    **{'ai_'+k:v for k,v in extras.items()})
    if source=='azure_shield':
        user=d.get('userPromptAnalysis')
        docs=d.get('documentsAnalysis',[])
        check(isinstance(docs,list) and (user is not None or len(docs)>0))
        parts=([('user',user)] if user is not None else [])+[('document',doc) for doc in docs]
        for i,(origin,item) in enumerate(parts):
            check(type(item['attackDetected']) is bool)
            yield row('inspect_input','observed',str(i),origin=origin,
                      signal='injection' if item['attackDetected'] else 'clear')
    elif source=='cloudtrail':
        if d.get('eventSource')!='bedrock.amazonaws.com' or d.get('eventType')!='AwsApiCall':
            return
        action={'DeleteModelInvocationLoggingConfiguration':'delete_logging',
                'DeleteGuardrail':'delete_guardrail'}.get(d.get('eventName'))
        if action:
            result='failed' if d.get('errorCode') or d.get('errorMessage') else 'success'
            yield row(action,result,object='bedrock')
    elif source=='guardduty':
        if d.get('source')!='aws.guardduty' or d.get('detail-type')!='GuardDuty Finding':
            return
        signal={'Impact:IAMUser/AnomalousModelInvocation':'invocation_anomaly',
                'Impact:IAMUser/CostHarvesting':'cost_anomaly',
                'Impact:IAMUser/PromptInjection.Direct':'direct_injection'}.get(d['detail']['type'])
        if signal:
            yield row('provider_finding','observed',object='guardduty',signal=signal)
    elif source=='ollama_proxy':
        # Contract for an authenticated gateway, not default Ollama logs.
        routes={('DELETE','/api/delete'),('POST','/api/pull'),('POST','/api/create'),('POST','/api/push')}
        if (d['method'],d['path']) not in routes:
            return
        check(d['client_policy'] in ('approved','unapproved','unknown'))
        check(type(d['status']) is int and 100<=d['status']<600)
        check(d['completion'] in ('success','failed','unknown'))
        outcome=d['completion'] if 200<=d['status']<300 else 'failed'
        yield row('model_admin',outcome,object='ollama',trust=d['client_policy'])
    elif source=='mcp_manifest':
        # Trusted client reports separate pinned and currently accepted tool records.
        pinned,active=d['approved'],d['active']
        check(type(d['accepted']) is bool)
        check(key(pinned['name'])==key(active['name']) and key(d['approved_server'])==key(d['active_server']))
        for field,obj,typ in [('description','description',str),('inputSchema','input_schema',dict)]:
            check(isinstance(pinned[field],typ) and isinstance(active[field],typ))
            binding='match' if digest(pinned[field])==digest(active[field]) else 'mismatch'
            yield row('register_tool','success' if d['accepted'] else 'denied',field,
                      protocol='mcp',object=obj,binding=binding)
    elif source=='tool_audit':
        # The caller supplies decisions from the PEP and a separate approval ledger.
        check(d['result'] in ('success','failed','denied','unknown'))
        check(d['approval'] in ('missing','denied','granted','not_required','unknown'))
        check(d['impact'] in ('low','high','unknown'))
        check(d['trust'] in ('approved','unapproved','unknown'))
        check(d['protocol'] in ('mcp','other'))
        check(d['lifecycle'] in ('active','suspended','unknown'))
        fields={k:d[k] for k in ('approval','impact','trust','protocol','lifecycle')}
        if d['approval']=='granted' and 'approved_digest' in d and 'executed_digest' in d:
            for k in ('approved_digest','executed_digest'):
                check(re.fullmatch('[0-9a-f]{64}',d[k]))
            fields['binding']='match' if d['approved_digest']==d['executed_digest'] else 'mismatch'
        yield row('invoke_tool',d['result'],**fields)
    elif source=='inventory':
        if d['type']=='sha256':
            value=d['value'].lower()
            check(re.fullmatch('[0-9a-f]{64}',value))
            if ('sha256',value) in HUNT:
                yield row('file_seen','observed',signal='listed_sha256')
        elif d['type']=='package':
            check(d['registry'] in ('npm','pypi'))
            check(d['result'] in ('success','failed','denied','observed'))
            name=d['name']
            if d['registry']=='pypi':
                name=re.sub(r'[-_.]+','-',name).lower()
            val=d['registry']+':'+name+'@'+d['version']
            if ('package',val) in HUNT:
                yield row('install_package',d['result'],signal='listed_package')
        else:
            raise ValueError('Unknown inventory type')
    else:
        raise ValueError('Unknown source')

def main():
    errors=0
    for number,line in enumerate(sys.stdin,1):
        try:
            rows=list(emit(json.loads(line)))
            for item in rows:
                print(json.dumps(item,sort_keys=True))
        except (KeyError,ValueError,TypeError,IndexError,AttributeError,OverflowError,RecursionError):
            print(f'Invalid envelope on line {number}. No fields copied.',file=sys.stderr)
            errors+=1
    return int(errors>0)

if __name__=='__main__':
    sys.exit(main())
