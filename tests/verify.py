"""Offline regression checks. No API keys or live engines are used."""
import configparser
import csv
import io
import ipaddress
import json
import re
import sqlite3
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

import jsonschema
import yaml

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'scripts'),str(ROOT/'adapters')]
import build as b
import hunt
import normalize

if not __debug__:
    raise SystemExit('Run without -O so all assertions are active.')

def read(path):
    return (ROOT/path).read_text(encoding='utf-8')

def lines(path):
    return [json.loads(x) for x in read(path).splitlines()]

def query(path,events):
    db=sqlite3.connect(':memory:')
    try:
        hunt.ingest(db,[json.dumps(e) for e in events])
        return db.execute(read('platforms/sql/'+path+'.sql')).fetchall()
    finally:
        db.close()

def matches(r,e):
    return all(e.get(k)==v for k,v in r['match'].items())

def deterministic():
    with tempfile.TemporaryDirectory() as temp:
        try:
            b.OUT=Path(temp)
            b.build()
            for f in b.OUT.rglob('*'):
                if f.is_file():
                    rel=f.relative_to(b.OUT)
                    assert (ROOT/rel).read_bytes()==f.read_bytes(), f'Stale output {rel}'
            for f in (ROOT/'platforms').rglob('*'):
                if f.is_file():
                    assert (b.OUT/f.relative_to(ROOT)).exists(),f'Untracked generated rule {f}'
        finally:
            b.OUT=ROOT
    print('PASS  Deterministic rebuild and platform file inventory')

def packs():
    assert len(b.BY_ID)==len(b.RULES)
    uuids=set()
    for f in list((ROOT/'platforms/sigma/rules').glob('*.yml'))+list((ROOT/'native/sigma-windows').glob('*.yml')):
        obj=yaml.safe_load(read(f))
        ident=uuid.UUID(obj['id'])
        assert ident not in uuids and obj['detection']['condition']=='selection'
        uuids.add(ident)
        if f.stem in b.BY_ID:
            assert obj['detection']['selection']==b.BY_ID[f.stem]['match']
    conf=configparser.ConfigParser(interpolation=None)
    conf.read_string(read('platforms/splunk/savedsearches.conf'))
    arm=b.load('platforms/sentinel/scheduled-rules.json')['resources']
    nd=lines('platforms/elastic/rules.ndjson')
    xml=ET.fromstring(read('platforms/wazuh/ai-rules.xml')).findall('rule')
    assert len(conf.sections())==len(arm)==len(nd)==len(xml)==len(b.RULES)
    assert len(set(x.attrib['id'] for x in xml))==len(xml)
    for i,r in enumerate(b.RULES):
        rid=r['id']
        assert r['refs'] and all(k in b.SOURCES for k in r['refs'])
        assert all(re.fullmatch('(?:LLM|ASI)(?:0[1-9]|10)',m) for m in r['mapping'])
        assert not arm[i]['properties']['enabled'] and not nd[i]['enabled']
        assert arm[i]['properties']['query']==read(f'platforms/sentinel/rules/{rid}.kql').strip()
        assert nd[i]==b.load(f'platforms/elastic/rules/{rid}.json')
        section=conf[conf.sections()[i]]
        assert section['disabled']=='1' and section['search']==read(f'platforms/splunk/rules/{rid}.spl').strip()
        assert {v.get('name'):v.text[1:-1] for v in xml[i].findall('field')}==r['match']
        terms=b.load(f'platforms/opensearch/rules/{rid}.json')['query']['bool']['filter']
        assert {k:v for item in terms for k,v in item['term'].items()}==r['match']
        for key,_,ext,*_ in b.PLATFORMS:
            body=read(f'platforms/{key}/rules/{rid}.{ext}')
            for field,value in r['match'].items():
                assert field in body and value in body,(rid,key,field)
    for f in (ROOT/'native/defender-xdr').glob('XDR*.kql'):
        projection=read(f).split('| project')[-1]
        assert all(k in projection for k in ('Timestamp','DeviceId','ReportId'))
    print(f'PASS  {len(uuids)} YAML rules, XML, JSON, saved searches, {len(b.RULES)*len(b.PLATFORMS)} event files checked for field/value presence')

def events():
    schema=b.load('schemas/event.schema.json')
    jsonschema.Draft202012Validator.check_schema(schema)
    validator=jsonschema.Draft202012Validator(schema)
    pos,neg=lines('tests/positive.jsonl'),lines('tests/negative.jsonl')
    for e in pos+neg+lines('tests/pairs.jsonl'):
        validator.validate(e)
    assert len(pos)==len(neg)==len(b.RULES)
    miss=0
    for p,n,r in zip(pos,neg,b.RULES):
        rid=r['id']
        assert [x['id'] for x in b.RULES if matches(x,p)]==[rid],rid
        assert not any(matches(x,n) for x in b.RULES)
        path='rules/'+rid
        assert len(query(path,[p]))==1 and not query(path,[n])
        for k in r['match']:
            if k in b.BASE:
                continue
            item=p.copy()
            del item[k]
            assert not query(path,[item]),(rid,k)
            miss+=1
    print(f'PASS  SQLite {len(pos)} positives, {len(neg)} negatives, {miss} missing-attribute cases')
    for s in b.SEQUENCES:
        path='sequences/'+s['id']
        a=b.event(b.BY_ID[s['first']])
        z=b.event(b.BY_ID[s['then']],s['seconds'])
        z['ai_run']=a['ai_run']
        assert len(query(path,[z,a]))==1
        for field,value in [('ai_run',None),('ai_actor','other'),('ai_org','different'),('ai_run','other'),
                            ('ai_ts',a['ai_ts']-1),('ai_ts',a['ai_ts']),('ai_ts',z['ai_ts']+1),('ai_result','denied')]:
            altered=dict(z)
            if value is None:
                del altered[field]
            else:
                altered[field]=value
            assert not query(path,[a,altered]),(path,field,value)
    print(f'PASS  {len(b.SEQUENCES)} inclusive sequence boundaries and {8*len(b.SEQUENCES)} invalid pairs')
    for v in b.VOLUME:
        path='volume/'+v['id']
        ev=[dict(ai_org='demo',ai_actor='one',ai_source='source',ai_event_id='evt'+str(i),
                 ai_ts=1800000000,**v['match']) for i in range(v['threshold'])]
        assert query(path,ev)[0][-1]==v['threshold'] and not query(path,ev[:-1])
        for k,value in [('ai_org','other'),('ai_actor','other'),('ai_ts',1800000000+v['seconds']),('ai_source','other')]:
            assert not query(path,ev[:-1]+[{**ev[-1],k:value}])
    print(f'PASS  {len(b.VOLUME)} volume thresholds and {5*len(b.VOLUME)} below-threshold or split groups')
    expected=b.load('tests/expected.json')
    raw=lines('tests/envelopes.jsonl')
    assert len(raw)==len(expected)
    rows=[]
    for x in raw:
        out=list(normalize.emit(x))
        for e in out:
            validator.validate(e)
        assert sorted(r['id'] for e in out for r in b.RULES if matches(r,e))==sorted(expected[x['id']]),x['id']
        rows+=out
    db=sqlite3.connect(':memory:')
    hunt.ingest(db,[json.dumps(e) for e in rows])
    hits=list(hunt.matches(db))
    assert len(hits)==sum(len(v) for v in expected.values())
    db.close()
    print(f'PASS  {len(raw)} raw envelopes, {len(rows)} normalized events, {len(hits)} expected SQLite matches')

def intelligence():
    assert len(set((r['type'],r['value']) for r in b.IOCS))==len(b.IOCS)
    assert b.IOCS==b.load('intelligence/indicators.json')
    for item in b.IOCS:
        typ,v=item['type'],item['value']
        assert item['source_url']==b.SOURCES[item['source_id']]['url']
        assert item['source_url'].startswith('https://') and item['reviewed']==b.DATE
        assert item['match_policy'] in ('hunt','context','research','corroborate','historical')
        assert all(not x.startswith(('=','+','-','@','\t','\r')) for x in item.values())
        if typ in ('md5','sha1','sha256'):
            assert len(v)=={'sha1':40,'md5':32,'sha256':64}[typ] and re.fullmatch('[a-f0-9]+',v)
        if typ=='ipv4':
            assert ipaddress.IPv4Address(v.replace('[.]','.')).is_global
        if typ=='package':
            assert re.fullmatch(r'(npm|pypi):@?[\w./-]+@\d+(\.\d+)+',v)
        if typ=='extension' and v.startswith('chrome:'):
            assert re.fullmatch(r'chrome:[a-p]{32}@[\d.]+',v)
        if typ in ('ipv4','domain','host_path','url'):
            assert '[.]' in v and '.' not in v.replace('[.]','') and item['match_policy']=='historical'
            if typ=='url':
                assert v.startswith(('hxxp://','hxxps://'))
        if item['match_policy']=='hunt':
            assert typ in ('sha256','package','ssh_fingerprint')
    for typ in ('sha256','package'):
        actual=set(read('intelligence/hunt-'+typ+'.txt').splitlines())
        assert actual=={v for t,v in normalize.HUNT if t==typ}
    print(f'PASS  {len(b.IOCS)} unique observables, format, sources, handling and export equality')

def links():
    n=0
    for p in ROOT.rglob('*.md'):
        if any(part.startswith('.') for part in p.relative_to(ROOT).parts):
            continue
        for link in re.findall(r'\]\(([^)\n]+)\)',read(p)):
            if link.startswith(('https://','http://','#')):
                continue
            target=(p.parent/link.split('#')[0]).resolve()
            assert target.is_relative_to(ROOT) and target.exists(),(p,link)
            n+=1
    print(f'PASS  {n} local Markdown link targets')

if __name__=='__main__':
    deterministic()
    packs()
    events()
    intelligence()
    links()
