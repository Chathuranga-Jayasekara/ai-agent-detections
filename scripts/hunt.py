"""Run the supplied SQL detections locally against ai1 JSONL. No network or log forwarding."""
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def ingest(db, stream):
    db.executescript((ROOT/'schemas/sqlite.sql').read_text(encoding='utf-8'))
    columns=[row[1] for row in db.execute('pragma table_info(ai_events)')]
    db.execute('CREATE INDEX sequence_keys ON ai_events(ai_org,ai_actor,ai_run,ai_ts)')
    sql='INSERT INTO ai_events VALUES ('+','.join('?' for _ in columns)+')'
    for n,line in enumerate(stream,1):
        try:
            item=json.loads(line)
            if (not isinstance(item,dict) or item.keys()-set(columns) or item.get('ai_schema')!='ai1'
                    or type(item['ai_ts']) is not int or item['ai_ts']<=0
                    or any(not isinstance(v,str) or not v.strip() or len(v)>160 for k,v in item.items() if k!='ai_ts')):
                raise ValueError
            db.execute(sql,[item.get(k) for k in columns])
        except (ValueError,KeyError,TypeError,sqlite3.Error,OverflowError) as exc:
            raise SystemExit(f'Invalid, incomplete or duplicate event on line {n}.') from None

def matches(db):
    db.row_factory=sqlite3.Row
    for path in sorted((ROOT/'platforms/sql').glob('*/*.sql')):
        for r in db.execute(path.read_text(encoding='utf-8')):
            keys=('ai_actor','ai_source','window_s','hits') if 'hits' in r.keys() else ('ai_event_id',) if 'ai_event_id' in r.keys() else ('first_id','second_id','elapsed_seconds')
            yield {'rule':path.stem,'ai_org':r['ai_org'],**{k:r[k] for k in keys}}

if __name__=='__main__':
    db=sqlite3.connect(':memory:')
    ingest(db,sys.stdin)
    for hit in matches(db):
        print(json.dumps(hit))
