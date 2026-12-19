"""Ready-to-publish files. Rendering/import never opens the YouTube API."""
from pathlib import Path
from datetime import datetime, timedelta
from urllib.parse import urlsplit
from contextlib import contextmanager
import hashlib, os, tempfile, shutil, fcntl, sys, re, zipfile
import hourly as h
from hourly import api, require, Stop

BANK=h.BASE.parent/'reserve'
STYLES=('vox_lowpoly','whiteboard')
GOAL=720
FILES=('video.mp4','video.txt','video.srt','post.json')
def sha(b):return hashlib.sha256(b).hexdigest()
def safe(s):return bool(re.fullmatch('[a-z0-9][a-z0-9-]{1,80}',s))
@contextmanager
def lock():
    BANK.mkdir(mode=0o700,parents=True,exist_ok=True)
    with (BANK/'lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        yield
def history():
    return h.p.history()+[h.get(f) for f in h.prior()]+[h.get(f) for f in (BANK/'used').glob('*.json')]
def sync(remote):
    # Remember matches even after they move past the API history window.
    seen={t for p in remote for t in tokens(p)}
    for p in catalog(all_items=True):
        if seen.intersection(tokens(p)):
            api.atomic(BANK/'used'/(p['slug']+'.json'),{k:p[k] for k in ('slug','sha256','source','trend_source','youtube_title')})
    return counts(catalog(history()))
def tokens(post):
    for k in ('source','trend_source','sha256','youtube_title','event','slug'):
        v=str(post.get(k) or '').strip().casefold()
        if v:yield ('url' if k in ('source','trend_source') else k,v)
def catalog(old=(),all_items=False):
    used={t for p in old for t in tokens(p)}
    rows=[]
    for path in sorted((BANK/'ready').glob('*/post.json')):
        p=h.get(path)
        require(not path.is_symlink() and not path.parent.is_symlink() and path.parent.name==p['slug'] and safe(p['slug']),'Sai thư mục video.')
        if not all_items and used.intersection(tokens(p)):continue
        rows.append(p)
        used.update(tokens(p))
    return sorted(rows,key=lambda p:p['made'])
def valid_at(p,at):
    if p['kind']=='archive':return True
    return p['kind']=='news' and all(timedelta(0)<=at-datetime.fromisoformat(x)<=timedelta(hours=48) for x in p['dates'])
def pick(items,key):
    at=h.hour(key)
    rows=[r for r in items if r['style']==h.style(key) and valid_at(r,at)]
    return min(rows,key=lambda x:(x['kind']!='news',x['made']),default=None)
def counts(rows):
    c={s:sum(1 for x in rows if x['kind']=='archive' and x['style']==s) for s in STYLES}
    return dict(ready=c,missing={s:max(0,GOAL-v) for s,v in c.items()},hours=min(c.values()),target=2*GOAL,
                fresh=sum(1 for x in rows if x['kind']=='news' and valid_at(x,h.now())))
def inspect(d,p):
    require(p['reviewed'] is True and p['made_for_kids'] is False and p['style'] in STYLES and p['kind'] in ('news','archive'),'Chưa duyệt bản dựng.')
    q=p['qc']
    require(q['frames']==1440 and q['samples']==120 and q['captions']==21 and -24<=q['lufs']<=-11 and q['peak']<=0,'Chất lượng chưa đạt.')
    desc=p['youtube_description']
    require('AI' in desc and 'giọng' in desc and len(p['youtube_title'])<=100 and len(desc.encode())<=5000 and not re.search('[<>]',desc+p['youtube_title']),'Thiếu ghi chú AI hoặc sai độ dài.')
    require(p['kind']!='archive' or ('TƯ LIỆU' in desc and re.search(r'\b(?:19|20)\d\d\b',p['event'])),'Thiếu mốc tư liệu.')
    hosts=set()
    for link,day in [('source','source_date'),('trend_source','trend_date')]:
        u=urlsplit(p[link])
        require(u.scheme=='https' and u.hostname and not u.username and p[link] in desc and p[day] in desc and datetime.strptime(p[day],'%Y-%m-%d').date()<=h.now().date(),'Cần nguồn có ngày.')
        hosts.add(u.hostname.removeprefix('www.'))
    require(len(hosts)==2 and len(p['dates'])==2,'Thiếu hai nguồn.')
    data=h.p.validate_video(d/'video.mp4')
    require(p['sha256']==sha(data) and all(sha((d/k).read_bytes())==p['checks'][k] for k in FILES[1:3]),'Tệp đã thay đổi.')
    require((d/'video.txt').read_text().startswith(p['youtube_title']+'\n\n'+desc+'\n\n'),'Bản mô tả bị thay đổi.')
    return data
@contextmanager
def stage(slug):
    require(safe(slug),'Mã video không hợp lệ.')
    base=BANK/'ready'
    base.mkdir(parents=True,exist_ok=True)
    dest=base/slug
    require(not dest.exists(),'Đã có bản dựng này.')
    with tempfile.TemporaryDirectory(dir=BANK) as tmp:
        d=Path(tmp)/slug
        d.mkdir()
        yield d
        d.rename(dest)
def store(doc,d,quality):
    s=doc['story']
    a,b=doc['sources']
    kind=doc.get('kind','archive')
    hook=s['scenes'][0]['lines'][0]
    refs='\n'.join(x['publisher']+' • '+x['date'][:10]+'\n'+x['url'] for x in (a,b))
    intro='TƯ LIỆU • Chuyện nghề và kỷ lục' if kind=='archive' else 'Tin giải trí và thể thao'
    desc=intro+'\n'+s['event']+'\n\nNguồn\n'+refs+"""

Video có dùng AI để biên tập và minh họa. Nhạc gốc và giọng tổng hợp Piper vi_VN-vais1000-medium đã phối lại. VAIS-1000 (CC BY 4.0)
https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus
https://creativecommons.org/licenses/by/4.0/
#Phim60S #Shorts"""
    lines=[v for x in s['scenes'] for v in x['lines']]
    require(lines==[v.splitlines()[-1] for v in (d/'loi.srt').read_text().strip().split('\n\n')],'Phụ đề sai lời.')
    title=s['title']+' #Shorts'
    p=dict(slug=doc['slug'],kind=kind,style=doc['style'],person=s['person'],event=s['event'],hook=hook,
           made=h.now().isoformat(),dates=[x['date'] for x in (a,b)],source=a['url'],trend_source=b['url'],
           source_date=a['date'][:10],trend_date=b['date'][:10],youtube_title=title,youtube_description=desc,
           reviewed=True,made_for_kids=False,qc=quality,sha256=sha((d/'tmp/news.mp4').read_bytes()))
    with lock():
        old=history()+catalog(all_items=True)
        require(not set(tokens(p)).intersection(t for x in old for t in tokens(x)),'Trùng video hoặc tư liệu.')
        if kind=='archive':require(counts(catalog(history()))['ready'][p['style']]<GOAL,'Đủ kho.')
        with stage(p['slug']) as tmp:
            shutil.copyfile(d/'tmp/news.mp4',tmp/'video.mp4')
            shutil.copyfile(d/'loi.srt',tmp/'video.srt')
            (tmp/'video.txt').write_text(title+'\n\n'+desc+'\n\nLỜI ĐỌC\n\n'+'\n'.join(lines)+'\n')
            p['checks']={k:sha((tmp/k).read_bytes()) for k in FILES[1:3]}
            inspect(tmp,p)
            api.atomic(tmp/'post.json',p)
    return p['slug']
def ingest(file):
    pins=h.get(h.BASE/'approved.json')
    with lock(), zipfile.ZipFile(file) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and set(names)=={s+'/'+n for s in pins for n in FILES},'Gói dự phòng không khớp.')
        require(all(i.file_size<150000000 if i.filename.endswith('.mp4') else i.file_size<250000 for i in z.infolist()),'Sai dung lượng.')
        for slug,digest in pins.items():
            raw=z.read(slug+'/post.json')
            require(sha(raw)==digest and safe(slug),'Sai mã kiểm tra gói.')
            dest=BANK/'ready'/slug
            if dest.exists():
                require(sha((dest/'post.json').read_bytes())==digest,'Đã có bản khác.')
                inspect(dest,h.get(dest/'post.json'))
                continue
            with stage(slug) as tmp:
                for name in FILES:(tmp/name).write_bytes(z.read(slug+'/'+name))
                p=h.get(tmp/'post.json')
                require(p['slug']==slug and p['kind']=='archive','Sai nhãn gói.')
                inspect(tmp,p)
def prepare(key,p):
    h.check_window(key)
    require(h.style(key)==p['style'] and valid_at(p,h.hour(key)),'Sai kiểu hoặc tin đã cũ.')
    d=BANK/'ready'/p['slug']
    data=inspect(d,p)
    row={k:p[k] for k in ('slug','kind','style','event','person','hook','source','source_date','trend_source','trend_date','youtube_title','sha256')}
    row.update(slot=key,status='prepared',publish_at=h.hour(key).isoformat(),channel=api.CHANNEL_ID,handle=api.HANDLE,provider='youtube-api',file=key+'.mp4',duration=60)
    h.unique(row)
    return row,p,data
def send(key,old,live=False,permit=None,expected=None):
    require(not os.environ.get('GITHUB_ACTIONS'),'Chỉ chạy trên máy được cấp quyền.')
    h.check_window(key)
    require(not (h.BASE.parent/key).exists(),'Khung đang có dự án khác.')
    p=pick(catalog(history()+old),key)
    require(p is not None,'Chưa có bản đạt yêu cầu đúng kiểu. Không đăng bù.')
    if expected is not None:require(p['slug']==expected,'Danh sách đã thay đổi. Chạy plan lại, chưa gửi.')
    bundle=prepare(key,p)
    plan=h.process(key,False,bundle)
    if not live:return dict(plan,slug=p['slug'],kind=p['kind'])
    h.OUT.mkdir(exist_ok=True,parents=True)
    for name in FILES[:3]:
        source=BANK/'ready'/p['slug']/name
        out=h.OUT/(key+source.suffix)
        require(not out.is_symlink() and (not out.exists() or out.read_bytes()==source.read_bytes()),'Khung đã có bản khác.')
        if not out.exists():os.link(source,out)
    if permit:permit()
    return h.process(key,True,bundle)
def main():
    action=sys.argv[1]
    if action=='inventory':return counts(catalog(history()))
    if action=='import':
        ingest(Path(sys.argv[2]))
        return counts(catalog(history()))
    if action=='sync':
        from independent import remote_history
        with (h.p.STATE/'lock').open('a') as f:
            fcntl.flock(f,fcntl.LOCK_EX)
            with lock():return sync(remote_history(h.identify(),pages=40))
    require(action in ('plan','submit'),'Sai lệnh.')
    if action=='submit':require(len(sys.argv)==4 and safe(sys.argv[3]),'Cần đúng mã slug đã duyệt của lượt plan.')
    key=sys.argv[2]
    with (h.p.STATE/'lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        require((h.BASE/'checkins'/(key+'.json')).is_file() and not (h.BASE.parents[1]/'revision').exists(),'Chỉ dùng cho khung Cloud đã nhận.')
        from independent import remote_history
        remote=remote_history(h.identify())
        with lock():
            sync(remote)
            return send(key,remote,action=='submit',expected=sys.argv[3] if action=='submit' else None)
if __name__=='__main__':
    try:h.p.show(main())
    except Exception as e:h.p.show({'error':h.p.message(e)});sys.exit(1)
