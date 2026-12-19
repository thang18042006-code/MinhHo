"""YouTube-only half-hourly news. Auth comes from the account already approved by the owner."""
from pathlib import Path
import argparse,os,sys,hashlib,fcntl,json,re,time,shutil,subprocess
from datetime import datetime, timedelta,timezone
from urllib.parse import urlsplit
from urllib.error import HTTPError
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent/'daily'/'direct'))
import platform_api as api, publish as p
from platform_api import require,Stop
os.umask(0o077)
VN=p.VN
STATE=BASE/'state'
OUT=p.OUT
SLOT='yt-%Y%m%d-%H%M'
def now():return datetime.now(VN)
def hour(key):
    require(bool(re.fullmatch('yt-[0-9]{8}-[0-9]{2}(?:00|30)',key or '')),'Cần mã giờ yt-YYYYMMDD-HH00 hoặc HH30.')
    try:return datetime.strptime(key,SLOT).replace(tzinfo=VN)
    except ValueError:raise Stop('Ngày giờ không hợp lệ.')
def style(key):return 'whiteboard' if hour(key).minute==30 else 'vox_lowpoly'
def nextkey(t):
    a=t.astimezone(VN)+timedelta(minutes=55)
    return a.replace(minute=30*(a.minute//30)).strftime(SLOT)
def check_window(key):
    target=hour(key);diff=(target-now()).total_seconds()
    require(0<diff<=55*60,'Sai lượt, không chuyển giờ.')
    api.check_time(target.timestamp())
    return int(target.timestamp())
def get(path):return json.loads(path.read_text())
def prior():return sorted(STATE.glob('yt-*.json'))
def persist(row):
    path=STATE/(row['slot']+'.json')
    if path.exists():
        old=get(path)
        require(old['sha256']==row['sha256'] and old.get('id',row.get('id'))==row.get('id'),'Bản ghi đã đổi.')
    row['updated']=now().isoformat(timespec='seconds')
    api.atomic(path,row)
    with (BASE/'history.jsonl').open('a') as f:
        f.write(json.dumps(row,ensure_ascii=False)+'\n')
        f.flush();os.fsync(f.fileno())
def identify():
    c=p.credentials()
    require(c['id']=='UCjCCIszO8Ugosy3927DLXWw' and api.HANDLE=='@60giayss','Sai kênh Phim 60S.')
    return c
def init(key,scratch=None):
    hour(key)
    dest=BASE.parent/key
    if scratch is not None:
        require(scratch.parent==BASE.parent and re.fullmatch('build-[a-f0-9]{20}',scratch.name),'Sai thư mục tạm.')
        dest=scratch
    require(not dest.exists() and not (STATE/(key+'.json')).exists(),'Đã có thư mục hoặc bản ghi. Đọc lại trước khi tiếp tục.')
    src=BASE.parent/'yt-special-20261219'
    dest.mkdir(mode=0o700)
    for k in ['audio','stills','frames','tmp','ref']:(dest/k).mkdir()
    for k in ['speak.py','mix.py','render.cjs','prep.py','test.sh','batch.sh','low.js','film.js','subs.js','land.json']:
        shutil.copy2(src/k,dest/k)
    subs=dest/'subs.js'
    subs.write_text(''.join(line for line in subs.read_text().splitlines(True) if 'Tantara' not in line))
    prep=dest/'prep.py'
    prep.write_text(prep.read_text().replace('Tantara','Phim 60S').replace('Sáu tập tuổi thơ','Tin nổi bật').replace('tantara.vox','news.vox'))
    speak=dest/'speak.py'
    speak.write_text(re.sub('  spoken=txt[^\n]*','  spoken=txt',speak.read_text()))
    shutil.copytree(src/'assets',dest/'assets')
    (dest/'models').symlink_to('../vox/models')
    for name in ('produce.sh','qc.sh','encode.sh'):
        s=(src/name).read_text().replace('tantara-60s.mp4','news.mp4').replace('ghe.mp4','news.mp4')
        s=s.replace('Tantara | Sáu tập tuổi thơ, bạn có tua không?','Phim 60S | Tin giải trí').replace('Nguồn Netflix, Netflix Tudum tuần kết thúc 13/12/2026 và Tuổi Trẻ 17/12/2026.','Nguồn tin trong phần mô tả.').replace('-crf 18 -maxrate 6500k -bufsize 12000k','-crf 21 -maxrate 3400k -bufsize 6500k')
        (dest/name).write_text(s)
    if style(key)=='whiteboard':
        (dest/'boards').mkdir()
        for name in ('film.js','low.js','prepare.py','prep.py','subs.js','render.cjs','test.sh','produce.sh','encode.sh','batch.sh'):
            (dest/name).unlink(missing_ok=True)
    meta={'slot':key,'style':style(key),'event':'','person':'','hook':'','source':'','source_date':'','trend_source':'','trend_date':'','youtube_title':'','youtube_description':'','made_for_kids':False,'reviewed':False,'sha256':''}
    api.atomic(dest/'post.json',meta)
    return {'folder':str(dest),'style':style(key),'publish':hour(key).isoformat()}
def details(key):
    d=BASE.parent/key;post=get(d/'post.json')
    require(post.get('style')==style(key),'Kiểu dựng không khớp khung.')
    if style(key)=='vox_lowpoly':
        require('TANTARA' not in (d/'film.js').read_text().upper() or 'tantara' in post.get('event','').casefold(),'Hãy thay toàn bộ cảnh mẫu trước.')
    else:
        receipt=get(d/'boards'/'render.json')
        require(receipt['style']=='whiteboard' and receipt['sha256']==hashlib.sha256((d/'tmp/news.mp4').read_bytes()).hexdigest(),'Thiếu bản dựng vẽ tay đã xác nhận.')
    require(post['slot']==key and post['made_for_kids'] is False,'Sai giờ hoặc đối tượng.')
    for k in ('event','person','hook','youtube_title','youtube_description','source','trend_source','source_date','trend_date'):
        require(isinstance(post.get(k),str) and post[k].strip(),'Thiếu '+k)
    title=post['youtube_title'];desc=post['youtube_description']
    require(len(title)<=100 and len(desc.encode())<=5000 and not re.search('[<>]',title+desc),'Kiểm tra độ dài hoặc ký tự.')
    for k in ['source','trend_source']:
        link=urlsplit(post[k])
        require(link.scheme=='https' and link.hostname and not link.username and post[k] in desc,'Cần ghi đường dẫn nguồn HTTPS trong mô tả.')
    require(post['source']!=post['trend_source'],'Cần hai nguồn khác nhau.')
    require(re.search(r'\bAI\b',desc,re.I) and 'giọng' in desc.casefold(),'Thiếu công khai AI và giọng tổng hợp.')
    for k in ('source_date','trend_date'):
        day=datetime.strptime(post[k],'%Y-%m-%d').date()
        require(day<=now().date(),'Kiểm tra ngày tin.')
        if k=='trend_date':require(0<=(now().date()-day).days<=2,'Chọn tin mới hơn.')
    return d,post
def pack(key):
    hour(key);d,post=details(key)
    require(not (STATE/(key+'.json')).exists(),'Đã có bản ghi.')
    src=d/'tmp/news.mp4'
    caps=[v for sc in get(d/'times.json') for v in sc['captions']]
    srt=(d/'loi.srt').read_text().strip()
    require(bool(caps) and all(0<=l['s']<l['e']<=60 and l['text'] in srt and (not i or caps[i-1]['e']<=l['s']) for i,l in enumerate(caps)),'Phụ đề không khớp.')
    subprocess.run(['ffmpeg','-loglevel','error','-nostdin','-xerror','-i',str(src),'-f','null','-'],check=True)
    copy=post['youtube_title']+'\n\n'+post['youtube_description']+'\n\nLỜI ĐỌC\n\n'+'\n'.join(x['text'] for x in caps)+'\n'
    (d/'noi-dung.txt').write_text(copy)
    OUT.mkdir(parents=True,exist_ok=True)
    for path,ext in [(src,'.mp4'),(d/'loi.srt','.srt'),(d/'noi-dung.txt','.txt')]:
        dest=OUT/(key+ext)
        require(not path.is_symlink() and not dest.is_symlink() and (not dest.exists() or path.read_bytes()==dest.read_bytes()),'Đã có tệp khác trong đầu ra.')
        if not dest.exists():shutil.copyfile(path,dest)
    video=p.validate_video(OUT/(key+'.mp4'))
    digest=hashlib.sha256(video).hexdigest()
    post.update(sha256=digest,reviewed=False)
    api.atomic(d/'post.json',post)
    return {'file':key+'.mp4','bytes':len(video),'sha256':digest,'reviewed':False}
def build(key):
    target=hour(key)
    d,post=details(key)
    video=p.validate_video(OUT/(key+'.mp4'))
    require(post['reviewed'] is True and post['sha256']==hashlib.sha256(video).hexdigest(),'Cần kiểm duyệt đúng bản MP4.')
    require((OUT/(key+'.txt')).read_text().startswith(post['youtube_title']+'\n\n'+post['youtube_description']+'\n\n'),'Nội dung khác bản đã lưu.')
    row={k:post[k] for k in ('slot','style','event','person','hook','source','source_date','trend_source','trend_date','youtube_title','sha256')}
    row.update(status='prepared',publish_at=target.isoformat(),channel=api.CHANNEL_ID,handle=api.HANDLE,provider='youtube-api',file=key+'.mp4',duration=60)
    return row,post,video
def unique(row):
    require(not (STATE/(row['slot']+'.json')).exists(),'Đã xử lý khung này. Chỉ kiểm tra trạng thái.')
    for prev in [get(path) for path in prior()]+p.history():
        require(row['sha256']!=prev.get('sha256') and row['slot']!=prev.get('slot'),'Trùng video hoặc giờ.')
        for k in ('event','youtube_title'):
            require(row[k].strip().casefold()!=str(prev.get(k,'')).strip().casefold(),'Trùng sự kiện hoặc tiêu đề.')
        if prev.get('slot','').startswith('yt-'):
            require(row['trend_source']!=prev.get('trend_source'),'Trùng bài tin đã sử dụng.')
def upload(c,when,post,video):
    body={'snippet':{'title':post['youtube_title'],'description':post['youtube_description'],'categoryId':'24','defaultLanguage':'vi','defaultAudioLanguage':'vi'},
          'status':{'privacyStatus':'private','publishAt':datetime.fromtimestamp(when,timezone.utc).isoformat().replace('+00:00','Z'),'containsSyntheticMedia':True,'selfDeclaredMadeForKids':False}}
    size=len(video)
    api.check_time(when)
    url=api.wire('https://www.googleapis.com/upload/youtube/v3/videos',method='POST',token=c['token'],params={'part':'snippet,status','uploadType':'resumable','notifySubscribers':'false'},extra={'X-Upload-Content-Length':str(size),'X-Upload-Content-Type':'video/mp4'},obj=body,location=True)
    u=urlsplit(url)
    require(u.scheme=='https' and u.netloc in api.YT_HOSTS and u.path.endswith('/youtube/v3/videos'),'Địa chỉ tải lên không hợp lệ.')
    step=4*1024**2
    for lo in range(0,size,step):
        hi=min(size,lo+step)
        api.check_time(when)
        hdr={'Authorization':'Bearer '+c['token'],'Content-Type':'video/mp4','Content-Range':f'bytes {lo}-{hi-1}/{size}'}
        try:
            req=api.Request(url,data=video[lo:hi],headers=hdr,method='PUT')
            with api.OPENER.open(req,timeout=100) as response:
                vid=json.load(response).get('id','')
                require(hi==size and re.fullmatch(r'[A-Za-z0-9_-]{11}',vid),'Chưa xác nhận mã video.')
                return vid
        except HTTPError as e:
            if e.code==308:
                r=e.headers.get('Range');e.close()
                require(hi<size and r==f'bytes=0-{hi-1}','Số byte đã nhận chưa rõ.')
                continue
            reason=''
            try:
                r=json.load(e)['error']['errors'][0]['reason']
                if re.fullmatch('[a-zA-Z0-9_.-]{1,60}',r):reason=r
            except Exception:pass
            finally:e.close()
            raise Stop(f'YouTube HTTP {e.code} {reason}')
    raise Stop('Chưa xác nhận mã video.')
def verify(c,row):
    if not row.get('id'):return row
    result=api.wire(api.YT+'videos',token=c['token'],params={'part':'snippet,status,processingDetails,contentDetails','id':row['id']})
    items=result.get('items',[])
    if not items:return row
    v=items[0];s=v['status']
    require(v['id']==row['id'] and v['snippet']['channelId']==api.CHANNEL_ID and v['snippet']['title']==row['youtube_title'],'Sai kênh, video hoặc tên.')
    proc=v.get('processingDetails',{}).get('processingStatus')
    status='unconfirmed'
    if s.get('uploadStatus') in ('failed','deleted','rejected') or proc in ('failed','terminated'):status='failed'
    elif s.get('privacyStatus')=='public' and s.get('uploadStatus')=='processed':status='published'
    elif s.get('privacyStatus')=='private' and s.get('publishAt'):
        status='scheduled' if api.timestamp(s['publishAt'])==int(hour(row['slot']).timestamp()) else 'time_mismatch'
    row.update(status=status,privacy=s.get('privacyStatus'),processing=proc,api_time=s.get('publishAt'),api_duration=v.get('contentDetails',{}).get('duration'),published_at=v['snippet'].get('publishedAt') if status=='published' else None)
    if status=='failed':row['error']=s.get('failureReason') or s.get('rejectionReason') or proc
    persist(row)
    return row
def process(key,live=False,prepared=None):
    row,post,video=build(key) if prepared is None else prepared
    unique(row)
    try:
        when=check_window(key)
        c=identify()
        api.yt_free(c,when,post['youtube_title'])
        check_window(key)
        if not live:return dict(ok=True,slot=key,live_submit=False,target=row['publish_at'])
        row.update(status='attempting')
        persist(row)
        vid=upload(c,when,post,video)
        row.update(status='submitted',id=vid,url='https://www.youtube.com/shorts/'+vid)
        persist(row)
        for delay in [0,4,9]:
            if delay:time.sleep(delay)
            verify(c,row)
            if row['status'] in ('scheduled','published','failed','time_mismatch'):break
    except Exception as e:
        if not live:raise
        row.update(status='not_sent' if row['status']=='prepared' else 'uncertain',error=p.message(e))
        persist(row)
    return row
def assigned(t):
    # Historical nextkey() is the Windows 40-minute calculation. Cloud uses the check-in clock.
    if (BASE.parents[1]/'revision').exists():return nextkey(t)
    from checkin import resolve
    try:return resolve(t)[1]
    except Stop:return None
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['key','start','ready','pack','plan','submit','status','recent'])
    parser.add_argument('key',nargs='?')
    args=parser.parse_args()
    key=args.key;action=args.action
    if action=='key':
        key=assigned(now());require(key,'Ngoài khung chuẩn bị.')
        print(key);return
    if action not in ['ready','recent']:hour(key)
    STATE.mkdir(mode=0o700,exist_ok=True)
    with (p.STATE/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if action=='ready':
            c=identify();api.yt_free(c,0,'')
            p.show(dict(confirmed=c['id'],handle=api.HANDLE,next_slot=assigned(now())))
        elif action=='start':p.show(init(key))
        elif action=='pack':p.show(pack(key))
        elif action in ['submit','plan']:p.show(process(key,action=='submit'))
        elif action=='status':
            row=get(STATE/(key+'.json'))
            p.show(verify(identify(),row) if row.get('id') else row)
        elif action=='recent':
            ctx=None
            for path in prior()[-48:]:
                r=get(path)
                if r.get('id') and r['status'] not in ['published','failed']:
                    ctx=ctx or identify()
                    verify(ctx,r)
                p.show({k:r.get(k) for k in ['slot','style','event','status','url','error']})
if __name__=='__main__':
    try:main()
    except Exception as e:p.show({'error':p.message(e)});sys.exit(1)
