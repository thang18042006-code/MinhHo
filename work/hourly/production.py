"""Morning desk and local preproduction. Nothing here can upload a video."""
from datetime import timedelta
import os,sys,shutil,hashlib,fcntl
from pathlib import Path
import hourly as h
import vault as v
from studio import editor, render, budget
from hourly import api, require, Stop

def start(now):
    date=(now-timedelta(hours=5)).date()
    return now.replace(year=date.year,month=date.month,day=date.day,hour=5,minute=0,second=0,microsecond=0)
def slots(now):
    return [(start(now)+timedelta(minutes=30*i)).strftime(h.SLOT) for i in range(48)]
def morning(now,prior):
    path=v.BANK/'day'/(start(now).date().isoformat()+'.json')
    if path.exists() and h.get(path)['leads']:return path
    leads=editor.shortlist(editor.discover(now,prior))
    plan=dict(prepared=now.isoformat(),leads=leads,slots=[dict(key=k,style=h.style(k)) for k in slots(now)])
    api.atomic(path,plan)
    return path
def targets(now,rows):
    # Choose the first uncovered slot before making more historical stories.
    first=(now+timedelta(minutes=40)).replace(second=0,microsecond=0)
    first+=timedelta(minutes=30-first.minute%30)
    pool=[p for p in rows if p['kind']=='news']
    gaps=[]
    imminent=False
    for i in range(4):
        k=(first+timedelta(minutes=30*i)).strftime(h.SLOT)
        p=v.pick(pool,k)
        if p:pool.remove(p)
        else:
            if i<2:imminent=True
            gaps.append(h.style(k))
    c=v.counts(rows)['ready']
    rest=sorted([s for s in v.STYLES if c[s]<v.GOAL],key=lambda s:c[s])
    return gaps,rest,imminent

def render_doc(doc,proof):
    require(shutil.disk_usage(v.BANK).free>4*1024**3,'Còn dưới 4 GiB. Dừng dựng.')
    kind=doc['style']
    require(kind in v.STYLES and v.safe(doc['slug']),'Sai kiểu hoặc mã bản dựng.')
    key='yt-20000101-'+('1100' if kind==v.STYLES[0] else '1130')
    # Unique scratch directory outside real posting slots. Only media plus proof is retained.
    d=h.BASE.parent/('build-'+os.urandom(10).hex())
    try:
        h.init(key,scratch=d)
        if doc.get('pronounce'):
            import json
            table=doc['pronounce']
            require(isinstance(table,dict) and all(type(k)==type(t)==str for k,t in table.items()),'Sai phiên âm.')
            api.atomic(d/'names.json',table)
            f=d/'speak.py'
            f.write_text(f.read_text().replace('  spoken=txt\n',"  spoken=txt\n  for k,v in json.loads(Path('names.json').read_text()).items():spoken=spoken.replace(k,v)\n"))
        if kind=='vox_lowpoly':
            f=d/'encode.sh'
            f.write_text(f.read_text().replace('-maxrate 3400k -bufsize 6500k','-maxrate 2300k -bufsize 4200k'))
        qc=render.render(d,doc['story'],kind)
        if proof:
            pair=proof['reports']
            editor.validate(doc['story'],pair,v.history()+v.catalog(all_items=True),h.now())
            require(all(proof['review'].get(k) is True for k in editor.REVIEW['properties']),'Thiếu kiểm tra tin.')
            require(doc['kind']=='news' or editor.dated(doc['story']),'Thiếu mốc sự kiện.')
        api.atomic(v.BANK/'proof'/(doc['slug']+'.json'),dict(doc=doc,proof=proof,qc=qc))
        return v.store(doc,d,qc)
    except BaseException:
        if (d/'tmp/render.log').exists():
            dest=v.BANK/'errors'
            dest.mkdir(exist_ok=True)
            shutil.copyfile(d/'tmp/render.log',dest/(doc['slug']+'.log'))
        raise
    finally:
        if d.is_dir() and not d.is_symlink():shutil.rmtree(d)

def local(now,prior,rows,plan):
    gaps,rest,imminent=targets(now,rows)
    if not gaps and not rest:return 'Đã đủ cả hai kiểu.'
    os.environ['PHIM60S_METER']='1'
    os.environ['PHIM60S_LEADS']=str(plan)
    a=budget.balance(now)
    if a['allowance']<3*budget.REQUEST:return 'Giữ token cho các lượt tiếp theo.'
    # Prefer news. If both imminent slots have a story, use spare work to top up the smaller archive.
    archive=bool(rest and not imminent)
    style=rest[0] if archive else gaps[0]
    pair,s,review=editor.draft(now,prior,archive=archive)
    slug=('archive-' if archive else 'news-')+hashlib.sha256(s['event'].encode()).hexdigest()[:20]
    doc=dict(slug=slug,style=style,kind='archive' if archive else 'news',story=s,
             sources=[dict(url=x['url'],date=x['date'],publisher=x['host']) for x in pair])
    return render_doc(doc,dict(reports=pair,review=review))
def main(action):
    require(not os.environ.get('GITHUB_ACTIONS'),'Chỉ dựng bằng máy được cấp quyền.')
    now=h.now()
    old=v.history()
    rows=v.catalog(old)
    prior=old+v.catalog(all_items=True)
    if action=='morning':
        path=morning(now,prior)
        return dict(plan=str(path),leads=len(h.get(path)['leads']),inventory=v.counts(rows))
    if action=='reviewed':
        require(len(sys.argv)==3,'Cần một mã kịch bản đã duyệt.')
        slug=sys.argv[2]
        require(v.safe(slug) and not (h.BASE.parents[1]/'revision').exists(),'Chỉ dùng bản đã duyệt trên Cloud.')
        doc=h.get(v.BANK/'briefs'/(slug+'.json'))
        require(doc['slug']==slug and doc.get('reviewed') is True and doc.get('kind') in ('news','archive'),'Chưa kiểm tra tư liệu.')
        require(not (v.BANK/'ready'/slug).exists(),'Đã có bản dựng.')
        return render_doc(doc,None)
    require(action=='warm','Sai lệnh.')
    from independent import permitted
    permitted()
    attempts=v.BANK/'attempts'
    attempts.mkdir(exist_ok=True,parents=True)
    key=now.replace(minute=now.minute//10*10)
    mark=attempts/key.strftime('%Y%m%d-%H%M')
    if mark.exists():return 'Đã thử trong 10 phút vừa qua.'
    mark.touch(exist_ok=False)
    return local(now,prior,rows,morning(now,prior))
if __name__=='__main__':
    try:
        v.BANK.mkdir(parents=True,exist_ok=True)
        with (v.BANK/'producer.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            h.p.show(main(sys.argv[1]))
    except Exception as e:h.p.show({'error':h.p.message(e)});sys.exit(1)
