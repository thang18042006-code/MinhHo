"""Suggest a topic for each regular slot, using a rolling 20-film target."""
from pathlib import Path
import json, re, sys, datetime
from collections import Counter
from zoneinfo import ZoneInfo
from slot_key import valid_slot,for_run
targets={'doi_song':6,'dien_anh':5,'bat_ngo':4,'xa_hoi':3,'cong_nghe':2}
def choices(rows,slot):
    records={}
    for row in rows:
        key=row.get('slot','')
        if not valid_slot(key) or key>=slot: continue
        if row.get('category') in targets and row.get('file'):
            records[key]=row['category']
    entries=sorted(records.items())[-19:]
    counts=Counter(c for _,c in entries)
    previous=[r.get('category') for r in rows if r.get('category') in targets and r.get('file')]
    last=entries[-1][1] if entries else previous[-1] if previous else None
    today={c for k,c in entries if k[:8]==slot[:8]}
    def score(c):
        return (counts[c]<targets[c],c!=last,targets[c]*(1+len(entries))/20-counts[c],c not in today)
    return sorted(targets,key=score,reverse=True),counts
if __name__=='__main__':
    now=datetime.datetime.now(ZoneInfo('Asia/Ho_Chi_Minh'))
    slot=sys.argv[1] if len(sys.argv)>1 else for_run(now)
    if not valid_slot(slot): raise ValueError('YYYYMMDD-HHMM')
    rows=[json.loads(t) for t in Path(__file__).with_name('history.jsonl').read_text().splitlines() if t.strip()]
    order,counts=choices(rows,slot)
    print('Gợi ý ưu tiên cho',slot,'→',', '.join(order))
    for c in targets: print(c,counts[c],'/',targets[c])
