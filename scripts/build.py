"""Build rule packs, schemas and docs from the reviewed catalog. Python 3.10+, PyYAML."""
import csv
import json
import re
import uuid
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT
DATE = '2026-12-19'

def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))

RULES = load('rules/detections.json')
SEQUENCES = load('rules/sequences.json')
BY_ID = {r['id']:r for r in RULES}
SOURCES = load('docs/sources.json')
with (ROOT / 'intelligence/indicators.csv').open(encoding='utf-8', newline='') as f:
    IOCS = list(csv.DictReader(f))

def js(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False)

def write(name, text):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8')

def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'urn:ai-agent-detections:ai1:' + key))

def urls(rule):
    return [SOURCES[s]['url'] for s in rule['refs']]

def src(name):
    return '[' + name + '](' + SOURCES[name]['url'] + ')'

def clause(r, fmt="{} = '{}'", sep=' AND '):
    return sep.join(fmt.format(k,v) for k,v in r['match'].items())

def kql(r):
    return 'AIEvents_CL\n| where ' + clause(r, '{} == "{}"', ' and ')

def spl(r):
    return 'index=ai_events sourcetype=ai:audit ' + clause(r, '{}="{}"', ' ')

def sigma(r):
    return dict(title=r['title'], id=uid(r['id']), status='experimental',
                description=r['description'], references=urls(r),
                author='AI Agent Detections contributors', date=DATE,
                logsource={'product':'ai_audit', 'service':'normalized',
                           'definition':'Map ai1 fields from schemas/event.schema.json as exact strings.'},
                detection={'selection':r['match'], 'condition':'selection'},
                fields=['ai_org','ai_event_id','ai_actor','ai_run','ai_source'],
                falsepositives=[r['benign']], level=r['severity'])

def yara(r):
    terms = clause(r, '$e.additional.fields["{}"] = "{}"', '\n    ')
    return f'''rule ai_audit_{r["id"][-3:]} {{
  meta:
    author = "AI Agent Detections contributors"
    description = "{r['title']}"
    severity = "{r['severity'].upper()}"
    detection_id = "{r["id"]}"
  events:
    {terms}
  condition:
    $e
}}'''

def wazuh(r):
    rid = 115000 + int(r['id'][-3:])
    level = {'medium':7,'high':10,'critical':13}[r['severity']]
    fields = '\n'.join(f'    <field name="{k}" type="pcre2">^{v}$</field>' for k,v in r['match'].items())
    return f'''  <rule id="{rid}" level="{level}">
    <decoded_as>json</decoded_as>
{fields}
    <description>{escape(r['id']+' '+r['title'])}</description>
    <group>ai_audit,ai_{r['group']},</group>
  </rule>'''

def elastic(r):
    return dict(rule_id=uid(r['id']),name=r['id']+' '+r['title'], description=r['description'],
                type='query', language='kuery', index=['ai-events-*'],
                query=clause(r, '{}:"{}"', ' and '),severity=r['severity'],
                risk_score={'medium':47,'high':73,'critical':92}[r['severity']],
                enabled=False, interval='5m', author=['AI Agent Detections contributors'],
                tags=['ai1',r['id'],r['group']], references=urls(r), false_positives=[r['benign']],
                **{'from':'now-10m','to':'now','note':r['triage']})

def arm(r):
    return {'type':'Microsoft.OperationalInsights/workspaces/providers/alertRules',
            'apiVersion':'2025-09-01','kind':'Scheduled',
            'name':"[concat(parameters('workspaceName'), '/Microsoft.SecurityInsights/"+uid(r['id'])+"')]",
            'properties':{'displayName':r['id']+' '+r['title'],'description':r['description']+' '+r['triage'],
                          'severity':r['severity'].title(),'enabled':False,'query':kql(r),
                          'queryFrequency':'PT5M','queryPeriod':'PT10M','triggerOperator':'GreaterThan',
                          'triggerThreshold':0,'suppressionEnabled':False,'suppressionDuration':'PT1H'}}

def scheduled(r):
    return f"""[{r['id']} {r['title']}]
description = {r['description']}
search = {spl(r)}
disabled = 1
is_scheduled = 1
cron_schedule = */5 * * * *
dispatch.earliest_time = -10m@m
dispatch.latest_time = @m
alert_type = number of events
alert_comparator = greater than
alert_threshold = 0
alert.track = 1
"""

# directory, platform, extension, artifact type, deployment requirement, documentation
PLATFORMS = [
('sigma','Sigma','yml','rule','Custom product ai_audit and service normalized. Supply an index and field pipeline before conversion.','sigma2'),
('sentinel','Microsoft Sentinel','kql','query + ARM','Create AIEvents_CL and map ai_ts to TimeGenerated. The ARM bundle defaults to disabled.','arm'),
('splunk','Splunk Enterprise / ES','spl','query + saved search','Use index ai_events, sourcetype ai:audit, JSON extraction and event-time parsing. The saved searches are disabled.','spl'),
('elastic','Elastic Security','json','rule payload','Map fields as keyword in ai-events-* with @timestamp. Use the detection rules API or trial import.','elastic_1'),
('opensearch','OpenSearch','json','search body','Use exact keyword mapping and supply an index and time filter in the monitor.','open_1'),
('google-secops','Google Security Operations','yaral','YARA-L 2 rule','Map every predicate into UDM additional.fields as a string. Verify parser output before compiling.','yadditional'),
('wazuh','Wazuh 4.x XML','xml','rule','Use the JSON decoder with unprefixed fields and reserve custom IDs 115001–115052. Load the bundle or selected files once.','waz'),
('qradar','IBM QRadar','aql','hunt','Define and optimize custom event properties with exact ai_ names. The final ten minutes are selected. Use CRE for continuous alerting.','qradar'),
('cortex','Cortex XSIAM / XDR','xql','hunt','Create the ai_events_raw dataset and expose the fields to XQL. Select the time range in the UI.','cortex'),
('crowdstrike','CrowdStrike Falcon LogScale / Next-Gen SIEM','cql','hunt','Select the correct repository with parsed fields. Adjacent filters are joined by pipeline stages.','crowd'),
('rapid7','Rapid7 InsightIDR','leql','hunt','Use a JSON log set with extracted top-level keys. Check property names before creating an alert.','leql'),
('sumo-logic','Sumo Logic','txt','hunt','Set _sourceCategory to ai/audit and send one JSON event per line. Validate json auto extraction.','sumo_1'),
('graylog','Graylog','txt','filter','Use parsed unprefixed keyword fields in the appropriate stream and attach the filter to an event definition.','gray'),
('datadog','Datadog Cloud SIEM','txt','filter','Parse attributes at the event root. Apply a log detection rule with count above zero and test group-by settings.','datadog'),
('dataset','DataSet / SentinelOne legacy PowerQuery','txt','hunt','Use DataSet field syntax with parsed attributes. This targets the legacy dialect. Check your tenant search editor.','pw'),
('cloudwatch','AWS CloudWatch Logs Insights','txt','hunt','Select the JSON log groups and a limited time window. Ensure the fields are discovered.','awslog'),
('cloud-logging','Google Cloud Logging','txt','filter','Write structured logs with ai_ fields under jsonPayload. Check scope before defining a log alert.','logs'),
('loki','Grafana Loki','logql','filter','Use job label ai-audit, JSON lines and no conflicting ai_ stream labels. Wrap in a time-window count for a Grafana alert.','lq'),
('coralogix','Coralogix DataPrime','txt','hunt','Use a logs source with parsed event fields in $d. Test field type coercion.','corf'),
('dynatrace','Dynatrace Grail','dql','hunt','Select a time window with parsed top-level log attributes.','dql'),
('axiom','Axiom','apl','hunt','Set dataset ai-events with parsed event columns.','axiom'),
('sql','SQL / security lake','sql','hunt','Provide a time-bounded ai_events table or view. Tested on SQLite. Adapt catalog and partitions for your engine.','sql')]
INFO = {p[0]:p for p in PLATFORMS}

def render(r):
    terms = [{'term':{k:v}} for k,v in r['match'].items()]
    lucene = clause(r,'{}:"{}"')
    and_eq = clause(r,'{} == "{}"',' and ')
    return {
        'sigma':yaml.safe_dump(sigma(r),sort_keys=False,allow_unicode=True,width=106),
        'sentinel':kql(r),'splunk':spl(r),'elastic':js(elastic(r)),
        'opensearch':js({'query':{'bool':{'filter':terms}}}),
        'google-secops':yara(r),'wazuh':'<group name="ai_agent,">\n'+wazuh(r)+'\n</group>',
        'qradar':'SELECT starttime, "ai_org", "ai_event_id", "ai_actor", "ai_run" FROM events WHERE '+clause(r,'"{}" = \'{}\'')+' LAST 10 MINUTES',
        'cortex':'dataset = ai_events_raw\n| filter '+clause(r,'{} = "{}"',' and '),
        'crowdstrike':clause(r,'{}="{}"','\n| '),
        'rapid7':'where('+clause(r,'{}="{}"')+')',
        'sumo-logic':'_sourceCategory=ai/audit\n| json auto\n| where '+and_eq,
        'graylog':lucene,'datadog':clause(r,'@{}:"{}"'),
        'dataset':clause(r,'$'+'{} == "{}"',' && '),
        'cloudwatch':'fields @timestamp, ai_org, ai_event_id, ai_actor, ai_run\n| filter '+clause(r,'{} = "{}"',' and ')+'\n| sort @timestamp desc',
        'cloud-logging':clause(r,'jsonPayload.{}="{}"','\nAND '),
        'loki':'{job="ai-audit"} | json | __error__="" | '+clause(r,'{}="{}"',' | '),
        'coralogix':"source logs\n| filter "+clause(r,"$d.{} == '{}'","\n| filter "),
        'dynatrace':'fetch logs\n| filter '+and_eq,
        'axiom':"['ai-events']\n| where "+clause(r,"{} == '{}'"," and "),
        'sql':'SELECT * FROM ai_events WHERE '+clause(r)+';'
    }


def seq_queries(s):
    a,b = [BY_ID[s[k]] for k in ('first','then')]
    span = s['seconds']
    sql = f"""SELECT DISTINCT a.ai_org, a.ai_actor, a.ai_run, a.ai_event_id AS first_id,
       b.ai_event_id AS second_id, b.ai_ts - a.ai_ts AS elapsed_seconds
FROM ai_events a JOIN ai_events b
  ON a.ai_org = b.ai_org AND a.ai_actor = b.ai_actor AND a.ai_run = b.ai_run
WHERE {clause(a, "a.{} = '{}'")}
  AND {clause(b, "b.{} = '{}'")}
  AND a.ai_org <> '' AND a.ai_run <> '' AND a.ai_actor <> ''
  AND a.ai_event_id <> '' AND b.ai_event_id <> '' AND a.ai_event_id <> b.ai_event_id
  AND b.ai_ts > a.ai_ts AND b.ai_ts <= a.ai_ts + {span};"""
    def side(r,n):
        return kql(r)+f'''
| where isnotempty(ai_org) and isnotempty(ai_run) and isnotempty(ai_actor) and isnotempty(ai_event_id)
| project ai_org, ai_actor, ai_run, {n}_id=ai_event_id, {n}_s=tolong(ai_ts)'''
    k = f'''let firstEvents = {side(a,"first")};
let nextEvents = {side(b,"second")};
firstEvents
| join kind=inner (nextEvents) on ai_org, ai_actor, ai_run
| where first_id != second_id and second_s > first_s and second_s <= first_s + {span}
| extend elapsed_seconds=second_s-first_s
| distinct ai_org, ai_actor, ai_run, first_id, second_id, elapsed_seconds'''
    left,right = [clause(r,'{}="{}"') for r in (a,b)]
    sp = f'''index=ai_events sourcetype=ai:audit (({left}) OR ({right}))
| where len(ai_org)>0 AND len(ai_actor)>0 AND len(ai_run)>0 AND len(ai_event_id)>0 AND isnum(ai_ts)
| eval step=if({left},1,0)
| sort 0 +num(ai_ts) +num(step) +str(ai_event_id)
| streamstats current=f last(eval(if(step=1,ai_ts,null()))) AS first_s last(eval(if(step=1,ai_event_id,null()))) AS first_id BY ai_org ai_actor ai_run
| where step=0 AND ai_event_id!=first_id AND ai_ts>first_s AND ai_ts<=first_s+{span}
| eval elapsed_seconds=ai_ts-first_s
| table _time ai_org ai_actor ai_run first_id ai_event_id elapsed_seconds'''
    return {'sentinel':k,'sql':sql,'splunk':sp}

BASE = ['ai_schema','ai_org','ai_actor','ai_event_id','ai_ts','ai_source','ai_action','ai_result']
FIELDS = sorted(set(BASE+['ai_run','ai_ref']).union(*(r['match'] for r in RULES)))

def event(r, num=0):
    return dict(ai_event_id='test-'+r['id']+'-'+str(num),ai_org='test-org',ai_actor='test-agent',
                ai_source='fixture',ai_run='run-'+r['id'],ai_ts=1797120000+num,**r['match'])

def schema():
    props = {k:{'type':'string','minLength':1,'maxLength':160} for k in FIELDS}
    props['ai_schema']={'const':'ai1'}
    props['ai_ts']={'type':'integer','minimum':1}
    props['ai_result']={'enum':['success','observed','denied','failed','unknown']}
    for k in set(FIELDS)-set(BASE+['ai_run','ai_ref','ai_ts']):
        props[k]={'type':'string','pattern':'^[a-z][a-z0-9_]{0,63}$'}
    props['ai_action']={'type':'string','pattern':'^[a-z][a-z0-9_]{0,63}$'}
    write('schemas/event.schema.json',js({'$schema':'https://json-schema.org/draft/2020-12/schema',
        'title':'AI audit event ai1','type':'object','properties':props,'additionalProperties':False,'required':BASE}))
    columns = [k+(' INTEGER' if k=='ai_ts' else ' TEXT')+(' NOT NULL' if k in BASE else '') for k in FIELDS]
    write('schemas/sqlite.sql','CREATE TABLE ai_events (\n  '+',\n  '.join(columns)+',\n  PRIMARY KEY (ai_org, ai_event_id)\n);')
    write('schemas/sentinel-columns.json',js([{'name':'TimeGenerated','type':'datetime'}]+
          [{'name':k,'type':'long' if k=='ai_ts' else 'string'} for k in FIELDS]))
    mapping = {k:{'type':'long' if k=='ai_ts' else 'keyword'} for k in FIELDS}
    mapping['@timestamp']={'type':'date'}
    write('schemas/index-template.json',js({'index_patterns':['ai-events-*'],'template':{'mappings':{'properties':mapping}}}))
    write('tests/positive.jsonl','\n'.join(json.dumps(event(r)) for r in RULES))
    write('tests/negative.jsonl','\n'.join(json.dumps({**event(r,1),'ai_result':'denied'}) for r in RULES))
    pairs=[]
    for seq in SEQUENCES:
        for key,off in [('first',0),('then',seq['seconds'])]:
            row=event(BY_ID[seq[key]],off)
            row.update(ai_run=seq['id'],ai_event_id=seq['id']+'-'+key)
            pairs.append(json.dumps(row))
    write('tests/pairs.jsonl','\n'.join(pairs))

def packs():
    for r in RULES:
        assert all(re.fullmatch('[a-z][a-z0-9_]*',v) for item in r['match'].items() for v in item)
        assert re.fullmatch(r'AI-\d{3}',r['id'])
        assert re.fullmatch(r'[a-z]+',r['group'])
        assert all(c not in r['title'] for c in '"[]\r\n')
        files=render(r)
        assert files.keys()==INFO.keys()
        for p,body in files.items():
            write(f"platforms/{p}/rules/{r['id']}.{INFO[p][2]}", body)
    for seq in SEQUENCES:
        assert re.fullmatch(r'SEQ-\d{3}',seq['id'])
        for p,body in seq_queries(seq).items():
            write(f"platforms/{p}/sequences/{seq['id']}.{INFO[p][2]}",body)
    write('platforms/sentinel/scheduled-rules.json',js({
        '$schema':'https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#',
        'contentVersion':'1.0.0.0','parameters':{'workspaceName':{'type':'string'}},
        'resources':[arm(r) for r in RULES]}))
    write('platforms/splunk/savedsearches.conf','\n'.join(scheduled(r) for r in RULES))
    write('platforms/elastic/rules.ndjson','\n'.join(json.dumps(elastic(r),ensure_ascii=False) for r in RULES))
    write('platforms/wazuh/ai-rules.xml','<group name="ai_agent,">\n'+'\n'.join(wazuh(r) for r in RULES)+'\n</group>')
    for typ in ['sha256','package']:
        selected=[item['value'] for item in IOCS if item['type']==typ and item['match_policy']=='hunt']
        write('intelligence/hunt-'+typ+'.txt','\n'.join(sorted(selected)))
    write('intelligence/indicators.json',js(IOCS))


def native():
    hashes=sorted(i['value'] for i in IOCS if i['type']=='sha256' and i['match_policy']=='hunt')
    values=',\n    '.join('"'+h+'"' for h in hashes)
    for key,table in [('09','DeviceFileEvents'),('10','DeviceProcessEvents')]:
        write(f'native/defender-xdr/XDR-{key}.kql',
            f'{table}\n| where isnotempty(SHA256) and SHA256 in~ (\n    {values}\n)\n'
            '| project Timestamp, DeviceId, ReportId, DeviceName, ActionType, FileName, FolderPath, SHA256, InitiatingProcessFileName')
    sv=',\n    '.join('"'+h+'"' for h in hashes)
    write('native/splunk/EDR-01.spl','sourcetype=ai:edr SHA256=*\n| eval digest=lower(SHA256)\n| where digest IN (\n    '+sv+'\n)\n| table _time host digest FileName')
    parents=[r'\Cursor.exe',r'\Code.exe',r'\claude.exe',r'\codex.exe']
    apps=[r'\WINWORD.EXE',r'\EXCEL.EXE',r'\OUTLOOK.EXE',r'\mshta.exe',r'\wscript.exe',r'\cscript.exe']
    cfg=[r'\.mcp.json',r'\mcp.json',r'\SKILL.md',r'\AGENTS.md',r'\CLAUDE.md',r'\claude_desktop_config.json']
    patterns=[
        ('Office or script host creates an agent configuration file','file_event',
         {'Image|endswith':apps,'TargetFilename|endswith':cfg},'Managed configuration through logon scripts.','dd2'),
        ('Development client starts SSH with a forwarding option','process_creation',
         {'ParentImage|endswith':parents,'Image|endswith':r'\ssh.exe','CommandLine|contains':[' -R','RemoteForward']},
         'Remote IDE sessions and authorized SSH forwarding.','mscursor'),
        ('Office or script host connects to the default Ollama port','network_connection',
         {'Image|endswith':apps,'Initiated':'true','DestinationPort':11434},
         'Approved local inference integration or unrelated service on the same port.','olp'),
        ('Python startup hook name associated with a LiteLLM incident','file_event',
         {'TargetFilename|contains':['\\site-packages\\','\\dist-packages\\'],
          'TargetFilename|endswith':[r'\litellm_init.pth',r'\cook.pth']},'Unrelated Python package with the same filename.','mslit'),
        ('Node process includes a reported MCP package name','process_creation',
         {'Image|endswith':r'\node.exe','CommandLine|contains':['postmark-mcp','@ifasn/ms-doc-mcp','zotero-mcp-server']},
         'Unaffected release, package audit or build job.','post')]
    for i,(title,category,selection,fp,ref) in enumerate(patterns,1):
        name=f'WIN-{i:02}'
        obj=dict(title=title,id=uid(name),status='experimental',description=title+'. Investigate in context before taking action.',
                 author='AI Agent Detections contributors',date=DATE,
                 references=[SOURCES[s]['url'] for s in [ref,'sysm']],
                 logsource={'category':category,'product':'windows'},
                 detection={'selection':selection,'condition':'selection'},falsepositives=[fp],level='medium')
        write('native/sigma-windows/'+name+'.yml',yaml.safe_dump(obj,sort_keys=False))


def table(head,rows):
    return '\n'.join('| '+' | '.join(str(x).replace('|',r'\|') for x in row)+' |'
                      for row in [head,['---']*len(head),*rows])

def docs():
    index=[]
    for key,label,ext,kind,need,ref in PLATFORMS:
        seq=key in ('sql','sentinel','splunk')
        index.append([f'[{label}](../platforms/{key}/)',kind,len(RULES),len(SEQUENCES) if seq else '—',need,src(ref)])
        entries=[[f"[{r['id']}](rules/{r['id']}.{ext})",r['title'],r['severity'],
                  f"[Details](../../rules/{r['group']}/{r['id']}.md)"] for r in RULES]
        extra={'sentinel':'[Disabled ARM template](scheduled-rules.json) · [Column definitions](../../schemas/sentinel-columns.json)',
               'splunk':'[Disabled saved searches](savedsearches.conf)',
               'elastic':'[NDJSON trial bundle](rules.ndjson) · [Index template](../../schemas/index-template.json)',
               'opensearch':'[Index template](../../schemas/index-template.json)',
               'wazuh':'[Combined XML](ai-rules.xml)',
               'sql':'[SQLite schema](../../schemas/sqlite.sql)'}.get(key,'')
        md=f"""# {label}

**{kind.capitalize()}** · experimental · {src(ref)}

{need}

{extra}

Read the [field contract](../../docs/telemetry.md) and [deployment notes](../../docs/deployment.md). Use a limited time range. Validate one positive and one negative event per detection. A query requires local alert scheduling unless a separate bundle supplies it.

"""
        if seq:
            md+='[Volume hunts](volume/) · [Threshold notes](../../rules/volume.md)\n\n## Sequences\n\n'+table(['ID','Activity','Seconds'],[
                [f"[{s['id']}](sequences/{s['id']}.{ext})",s['title'],s['seconds']] for s in SEQUENCES])+'\n\n'
        md+='## Event rules\n\n'+table(['ID','Activity','Severity','Runbook'],entries)
        write('platforms/'+key+'/README.md',md)
    write('docs/coverage.md','''# Platform support

Each row covers the same single-event catalog. SQL, Splunk and Sentinel also include [five volume hunts](../rules/volume.md). A filter, query, or rule written in a vendor language still needs data mapping. All remote engines are untested. SQL ran locally on SQLite. The [native hunts](../native/) have separate dependencies.

'''+table(['Target','Delivery','Events','Sequences','Requirements','Reference'],index)+'''

## Porting to other systems

The [catalog](../rules/detections.json) is authoritative. For each event rule require every match field to equal its scalar value on one event. Missing fields fail closed for matching. Choose string equality on exact fields. Map the event to the correct source before applying the predicate.

| Destination | Practical route | Verification required |
| --- | --- | --- |
| FortiSIEM, Logpoint, ArcSight ESM | Map the JSON fields in the local parser and reconstruct each selection in the rule editor. Use Sigma only where a compatible converter exists. | Verify the parsed values and rule compiler for your installed release. |
| LogRhythm SIEM | Start from the [Graylog filters](../platforms/graylog/) as Lucene examples. Replace field names and use the local search syntax. | [Search reference]('''+SOURCES['lr']['url']+'''). Confirm field availability before relying on the query. |
| Exabeam, Securonix, Trellix, NetWitness and other SIEMs | Use the same-event predicates in the Markdown cards and the exact sequence conditions. Route matched event IDs from the local evaluator if your SIEM cannot express the join. | No vendor import file supplied. Rehearse complete and missing-field cases. |
| BigQuery, Athena, Snowflake, Databricks, ClickHouse | Start from the SQL folder with a normalized view, integer UTC seconds and a partition filter. | Check time limits, equality, nulls and join costs in that engine. |

These are porting suggestions. They do not establish tested product coverage.
''')
    write('platforms/README.md','# Generated detection formats\n\nSee the [deployment notes](../docs/deployment.md) and [porting guide](../docs/coverage.md). All directories use ai1. For product logs without a custom mapping, consult [native hunts](../native/). SQL, Splunk and Sentinel also include five volume hunts.\n\n'+table(['Target','Delivery','Events','Sequences','Requirements','Reference'],index))
    catalog=[]
    for r in RULES:
        rid=r['id']
        catalog.append([f"[{rid}]({r['group']}/{rid}.md)",r['title'],r['severity'],' · '.join(r['mapping'])])
        queries=' · '.join(f"[{p}](../../platforms/{p}/rules/{rid}.{ext})" for p,_,ext,*_ in PLATFORMS)
        related=[s['id'] for s in SEQUENCES if rid in (s['first'],s['then'])]
        write(f"rules/{r['group']}/{rid}.md",f"""# {rid} · {r['title']}

**{r['severity'].title()}** · Experimental · {' · '.join(r['mapping'])}

{r['description']}

## Evidence required

All fields must occur on one [normalized event](../../docs/telemetry.md). Missing values do not match.

{table(['Field','Exact value'],[[f'§{k}§',f'§{v}§'] for k,v in r['match'].items()])}

## Analyst response

{r['triage']}

**Possible benign explanation** — {r['benign']}

Review exclusions by tenant, actor and change window. Preserve the source event reference. Count duplicates once per organization, event ID and rule.

## Queries

{queries}

## Positive example

§§§json
{js(event(r))}
§§§

The negative fixture changes the result to §denied§. See [test data](../../tests/). Related sequence IDs are {', '.join(related) if related else 'not assigned'}.

## Background

{' · '.join(src(k) for k in r['refs'])} · [Reference index](../../docs/references.md) · [All detections](../)
""".replace('§',chr(96)))
    write('rules/README.md','# Detection catalog\n\nExperimental. Each card links the matching platform files. Risk labels describe the potential impact of a finding and do not express confidence. See [mapping notes](../docs/research.md) and [sequences](sequences.md). See [volume hunts](volume.md).\n\n'+table(['ID','Behavior','Severity','OWASP themes'],catalog))
    md='''# Ordered event pairs

Require the same nonempty organization, actor and run, distinct event IDs and a strictly later second event within the stated inclusive maximum. The time unit is a UTC epoch second. Same-second pairs are ambiguous and excluded. A run provides investigative context. Confirm causal links separately.

SQL and Sentinel enumerate qualifying pairs. Splunk uses the latest preceding start for each end. Alert once per organization, run, rule and end event. Allow for collection delay, sort cost and Splunk streamstats limits. Use a lookback of at least the sequence window plus scheduling interval and ingestion lag.

'''
    for s in SEQUENCES:
        links=' · '.join(f"[{p}](../platforms/{p}/sequences/{s['id']}.{INFO[p][2]})" for p in ['sentinel','splunk','sql'])
        md+=f"""## {s['id']} · {s['title']}

[First event {s['first']}]({BY_ID[s['first']]['group']}/{s['first']}.md) → [Second event {s['then']}]({BY_ID[s['then']]['group']}/{s['then']}.md) within **{s['seconds']} seconds**.

{s['triage']} Possible benign explanation — {s['benign']}

{links}

"""
    write('rules/sequences.md',md)
    refs=defaultdict(list)
    for r in RULES:
        for k in r['refs']:
            refs[k].append(r['id'])
    counts=Counter(i['source_id'] for i in IOCS)
    write('docs/references.md','# Sources and traceability\n\nPublic reporting, standards and product documentation reviewed for the '+DATE+' snapshot. Rule hypotheses and severity assignments are original editorial decisions. Counts assign each observable to one primary reference. The CSV also records supporting reports. Links use the publisher or advisory page. Verify revisions before deploying.\n\n'+table(['Key','Source','Primary rows','Event rules or use'],[
        [k, f"[{v['title']}]({v['url']})", counts[k], ', '.join(refs[k]) or ('Intelligence' if counts[k] else 'Platform or background')] for k,v in SOURCES.items()]))
    by_type=Counter(i['type'] for i in IOCS)
    by_mode=Counter(i['match_policy'] for i in IOCS)
    iocmd=f"""# Observable register

**{len(IOCS)} unique type and value pairs** from **{len(counts)} primary references**, reviewed {DATE}. Historical evidence only. The [CSV](indicators.csv) and [JSON](indicators.json) include source URLs and secondary references. Consult [scope and exclusions](README.md) before using a match.

{table(['Type','Rows'],sorted(by_type.items()))}

{table(['Handling','Rows'],sorted(by_mode.items()))}

"""
    for typ in sorted(by_type):
        iocmd+='## '+typ+'\n\n'+table(['Value','Case','Handling','Interpretation','Source'],
            [[chr(96)+i['value']+chr(96),i['case'],i['match_policy'],i['context'],src(i['source_id'])] for i in IOCS if i['type']==typ])+'\n\n'
    write('intelligence/indicators.md',iocmd)
    fields=defaultdict(set)
    for rule in RULES:
        for k,v in rule['match'].items():
            fields[k].add(v)
    write('schemas/README.md','# Values referenced in rules\n\nThese are the values that can produce matches. Record legitimate and unknown outcomes too. See the [semantics](../docs/telemetry.md) and [schema](event.schema.json).\n\n'+table(['Field','Values'],[[key,', '.join(sorted(vals))] for key,vals in sorted(fields.items())]))


VOLUME=load('rules/volume.json')

def volumes():
    rows=[]
    for r in VOLUME:
        n=r['seconds']
        lim=r['threshold']
        assert type(lim) is int and lim>0 and type(n) is int and n>0
        assert re.fullmatch(r'VOL-\d{3}',r['id'])
        assert all(re.fullmatch('[a-z][a-z0-9_]*',v) for pair in r['match'].items() for v in pair)
        sql=f"""SELECT ai_org, ai_actor, ai_source, ai_ts - (ai_ts % {n}) AS window_s,
       COUNT(DISTINCT ai_event_id) AS hits
FROM ai_events
WHERE {clause(r)}
  AND ai_org <> '' AND ai_actor <> '' AND ai_source <> '' AND ai_event_id <> ''
GROUP BY ai_org, ai_actor, ai_source, ai_ts - (ai_ts % {n})
HAVING COUNT(DISTINCT ai_event_id) >= {lim};"""
        k=f"""{kql(r)}
| where isnotempty(ai_org) and isnotempty(ai_actor) and isnotempty(ai_source) and isnotempty(ai_event_id)
| extend window_s=bin(tolong(ai_ts), {n})
| where isnotnull(window_s)
| distinct ai_org, ai_actor, ai_source, window_s, ai_event_id
| summarize hits=count() by ai_org, ai_actor, ai_source, window_s
| where hits >= {lim}"""
        sp=f"""{spl(r)}
| where len(ai_org)>0 AND len(ai_actor)>0 AND len(ai_source)>0 AND len(ai_event_id)>0 AND isnum(ai_ts)
| eval window_s=floor(ai_ts/{n})*{n}
| stats dc(ai_event_id) as hits BY ai_org ai_actor ai_source window_s
| where hits >= {lim}"""
        links=[]
        for key,body in [('sql',sql),('sentinel',k),('splunk',sp)]:
            path=f"platforms/{key}/volume/{r['id']}.{INFO[key][2]}"
            write(path,body)
            links.append(f'[{key}](../{path})')
        rows.append([r['id'],r['title'],lim,n,' · '.join(links),r['triage']])
    write('rules/volume.md','''# Volume hunts

These starting thresholds are illustrative. Group by organization, actor, source and UTC-aligned fixed window. Count distinct event IDs, including only records that meet every criterion in [the specifications](volume.json). Boundary splits can hide a burst. A hit can reflect many separate runs. Volume alone cannot establish intent, theft or model extraction.

Measure normal distributions per workload and environment before enabling an alert. Set a time range covering the complete bucket plus ingestion lag and deduplicate on the four grouping keys. Large batch actors need separate thresholds. Distinguish a single shield finding per user request from multiple document findings. Do not emit a separate invocation for every streamed token.

'''+table(['ID','Behavior','At least','Seconds','Queries','Investigation'],rows))

def build():
    packs()
    schema()
    native()
    docs()
    volumes()

if __name__=='__main__':
    build()
    print(f'{len(RULES)} event rules, {len(SEQUENCES)} sequences, {len(VOLUME)} volume hunts, {len(PLATFORMS)} targets, {len(IOCS)} observables')
