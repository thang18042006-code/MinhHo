"""One reviewed slot, two independent providers. Status commands never upload."""
import argparse, fcntl, hashlib, json, os, re, subprocess, sys, tempfile, time
from datetime import datetime
from pathlib import Path
import platform_api as api
from platform_api import require, Stop

DAILY=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(DAILY))
from slot_key import VN, SLOTS, valid_slot
WORK=DAILY.parent
OUT=WORK.parent/'output'
LOG=DAILY/'history.jsonl'
STATE=DAILY/'direct-state'
FNS=('youtube','facebook')
PROFILE='phimtrong60s'
ROUTES={'youtube':'youtube-api','facebook':'upload-post'}
POLICY={'providers':ROUTES,'channel_id':api.CHANNEL_ID,'handle':api.HANDLE,
        'page':api.PAGE,'profile':PROFILE}
def message(e):
    return str(e) if isinstance(e,Stop) else 'Lỗi '+type(e).__name__+' trong kết nối hoặc dữ liệu.'
def show(data):
    print(json.dumps(data,ensure_ascii=False))
def date_for(key):
    require(valid_slot(key),'Khóa giờ đăng không hợp lệ.')
    return datetime.strptime(key,'%Y%m%d-%H%M').replace(tzinfo=VN)
def timer(key):
    scheduled=date_for(key)
    start=next(hour for hour,suffix in SLOTS.items() if suffix==key[9:])
    now=datetime.now(VN)
    require(now.date()==scheduled.date() and now.hour>=start,'Chỉ gửi trong lượt được giao, đúng ngày Việt Nam.')
    api.check_time(scheduled.timestamp())
    return int(scheduled.timestamp())
def history():
    return [json.loads(line) for line in LOG.read_text().splitlines() if line.strip()]
def snapshot(row):
    # Write the durable reservation before any media request, even if the journal fails later.
    row['updated']=datetime.now(VN).isoformat(timespec='seconds')
    api.atomic(STATE/(row['slot']+'.json'),row)
    rows=history()
    for i,r in enumerate(rows):
        if r.get('slot')==row['slot']:
            require(r.get('provider')==row['provider'] and r.get('sha256')==row['sha256'],'Đụng khóa trong lịch sử.')
            rows[i]=row
            break
    else:
        rows.append(row)
    fd,tmp=tempfile.mkstemp(dir=LOG.parent)
    try:
        with os.fdopen(fd,'w') as f:
            for item in rows:
                f.write(json.dumps(item,ensure_ascii=False)+'\n')
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,LOG)
    finally:
        Path(tmp).unlink(missing_ok=True)

def validate_video(path):
    require(path.suffix=='.mp4' and path.is_file() and not path.is_symlink(),'Thiếu MP4 của khung.')
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
    v,a=meta['streams']
    require((v['codec_name'],v['width'],v['height'],v['pix_fmt'])==('h264',1080,1920,'yuv420p'),
            'Cần H.264 dọc 1080 × 1920 YUV 4:2:0.')
    require(a['codec_name']=='aac' and a['channels']==2 and int(a['sample_rate'])==48000,'Cần AAC stereo 48 kHz.')
    require(all(abs(float(t['duration'])-60)<0.01 for t in (v,a,meta['format'])),'Thời lượng không đúng 60 giây.')
    require(0<path.stat().st_size<150_000_000,'Sai kích cỡ tệp của quy trình.')
    for ext in ('.srt','.txt'):
        side=path.with_suffix(ext)
        require(side.is_file() and not side.is_symlink() and side.read_text().strip(),'Thiếu '+ext)
    return path.read_bytes()

def build(key):
    dt=date_for(key)
    file=OUT/('phim-'+key+'.mp4')
    post=json.loads((WORK/key/'post.json').read_text())
    required=('film','original','category','hook','source','trend_source','trend_date',
              'youtube_title','youtube_description','facebook_title','facebook_description')
    for k in required:
        require(isinstance(post.get(k),str) and post[k].strip(),'post.json thiếu '+k)
        post[k]=post[k].strip()
    require(post.get('slot')==key and post['category'] in ('doi_song','dien_anh','bat_ngo','xa_hoi','cong_nghe'),
            'Sai khung hoặc nhóm chủ đề.')
    require(post.get('reviewed') is True and post.get('made_for_kids') is False,'Chưa kiểm duyệt hoặc sai đối tượng.')
    require(all(post[k].startswith('https://') for k in ('source','trend_source')),'Thiếu nguồn HTTPS.')
    require(len(post['youtube_title'])<=100 and len(post['youtube_description'].encode())<=5000
            and not re.search('[<>]',post['youtube_title']+post['youtube_description']),'Kiểm tra độ dài hoặc ký tự tiêu đề/mô tả YouTube.')
    for network in FNS:
        d=post[network+'_description']
        require(post['source'] in d and re.search(r'\bAI\b',d,re.I) and 'giọng' in d.lower(),
                network+' thiếu nguồn hoặc công khai giọng đọc AI.')
    video=validate_video(file)
    digest=hashlib.sha256(video).hexdigest()
    require(post.get('sha256')==digest,'Tệp khác bản đã kiểm duyệt.')
    row={k:post[k] for k in required if not k.endswith('_description')}
    row.update(slot=key,date=dt.date().isoformat(),intended_slot=dt.isoformat(),timezone='Asia/Ho_Chi_Minh',
               provider='split',duration=60,file=file.name,sha256=digest,status='prepared',
               youtube={'status':'not_sent','handle':api.HANDLE,'channel_id':api.CHANNEL_ID,'provider':ROUTES['youtube']},
               facebook={'status':'not_sent','page':api.PAGE,'profile':PROFILE,'provider':ROUTES['facebook']})
    return row,post,video

def unclaimed(row):
    prior=history()+[json.loads(p.read_text()) for p in STATE.glob('*.json')]
    for prev in prior:
        require(prev.get('slot')!=row['slot'],'Khung đã có nhật ký, chỉ kiểm tra trạng thái.')
        require(prev.get('sha256')!=row['sha256'],'Trùng video đã lưu.')
        names=lambda v:{v[k].strip().casefold() for k in ('film','original') if v.get(k)}
        require(not names(prev)&names(row),'Phim đã có trong nhật ký.')

def connections():
    try:
        active=api.secret('enabled')==POLICY
    except (OSError,ValueError,Stop):
        active=False
    return {'youtube':(api.ACCESS/'youtube.json').is_file(),'facebook':'upload-post',
            'enabled':active,'profile':PROFILE,'page':api.PAGE,'providers':ROUTES}

def enabled():
    require(connections()['enabled'],'Chưa bật lịch dùng YouTube API và Facebook Upload-Post.')

def credentials(require_enabled=True):
    if require_enabled:
        enabled()
    ctx=api.youtube()
    require(ctx['id']==api.CHANNEL_ID,'Sai ID kênh YouTube.')
    return ctx

def activate():
    ctx=credentials(False)
    api.yt_free(ctx,0,'')
    api.save('enabled',POLICY)
    return connections()

def aggregate(row):
    if row['youtube']['status']=='not_requested':
        row['status']=row['facebook']['status']
        return
    pair=[row[k]['status'] for k in FNS]
    row['status']=pair[0] if pair[0]==pair[1] else 'check_channels'

def inspect(row,ctx=None,wait=False):
    when=int(date_for(row['slot']).timestamp())
    channel=row['youtube']
    vid=channel.get('id')
    if not vid or channel['status']=='published':
        return row
    try:
        c=ctx if ctx else credentials(False)
        for delay in ([0,3,8,15] if wait else [0]):
            if delay:
                time.sleep(delay)
            result=api.status_yt(c,vid,when)
            if result['status']!='unconfirmed':
                break
        channel.pop('error',None)
        channel.update(result)
    except Exception as e:
        channel.update(error=message(e),status='unconfirmed')
    aggregate(row)
    snapshot(row)
    return row

def submit(key):
    row,post,video=build(key)
    unclaimed(row)
    try:
        when=timer(key)
        enabled()
    except Exception as e:
        row.update(status='not_sent',reason=message(e))
        snapshot(row)
        return row
    row['facebook']['status']='pending_check'
    row['status']='reserved'
    snapshot(row)
    def record(**data):
        row['youtube'].update(data)
        aggregate(row)
        snapshot(row)
    try:
        ctx=credentials()
        api.yt_free(ctx,when,post['youtube_title'])
        timer(key)
        enabled()
        record(status='attempting')
        api.put_yt(ctx,when,post,video,record)
    except Exception as e:
        record(status='uncertain' if row['youtube']['status']!='not_sent' else 'not_sent',error=message(e))
        return row
    return inspect(row,ctx,wait=True)

def facebook_only(key):
    row,post,video=build(key)
    unclaimed(row)
    row['youtube']={'status':'not_requested'}
    try:
        timer(key)
        enabled()
        row['facebook']['status']='pending_check'
    except Exception as e:
        row['facebook'].update(status='not_sent',reason=message(e))
    aggregate(row)
    snapshot(row)
    return row

def fb_info(key):
    row=known(key)
    fb=row['facebook']
    require(row.get('provider')=='split' and fb.get('page')==api.PAGE and fb.get('profile')==PROFILE
            and fb.get('provider')=='upload-post','Sai đích Facebook.')
    return row

def fb_prepare(key,reserve=False):
    enabled()
    row=fb_info(key)
    require(row['facebook']['status']=='pending_check','Không được gửi lại Facebook.')
    meta,post,video=build(key)
    require(meta['sha256']==row['sha256'] and meta['facebook_title']==row['facebook_title'],
            'Khác phiên bản đã kiểm duyệt.')
    timer(key)
    if reserve:
        require(len(video)<=7350000,'Vượt kích thước truyền Facebook.')
        row['facebook']['status']='attempting'
        aggregate(row)
        snapshot(row)
    return {'key':key,'time':row['intended_slot'],'size':len(video),'file':row['file'],
            'sha256':row['sha256'],'title':post['facebook_title'],'description':post['facebook_description'],
            'page':api.PAGE,'user':PROFILE,'path':str(OUT/row['file']),'reserved':reserve}

def fb_result(key,status,job='-',req='-',postid='-',when='-',reason='-'):
    row=fb_info(key)
    fb=row['facebook']
    before=fb['status']
    require(status in ('scheduled','published','not_sent','unconfirmed','failed','submitted'),'Sai trạng thái.')
    require(before in ('pending_check','attempting','submitted','scheduled','unconfirmed'),'Không ghi đè kết quả.')
    require((before=='pending_check')==(status=='not_sent'),'Không được hủy khóa đã gửi.')
    for field,value in [('job_id',job),('request_id',req)]:
        if value!='-':
            require(re.fullmatch(r'[A-Za-z0-9_-]{5,120}',value) and fb.get(field,value)==value,'Sai mã tác vụ.')
            fb[field]=value
    if status=='scheduled':
        require(fb.get('job_id') and str(int(date_for(key).timestamp()))==when,'Giờ hoặc mã hẹn không khớp.')
        fb['timestamp']=int(when)
    if status=='published':
        require(postid.isdigit() and (fb.get('request_id') or fb.get('job_id')),'Thiếu mã bài đăng.')
        fb.update(platform_post_id=postid,url='https://www.facebook.com/reel/'+postid)
    if reason!='-':
        require(re.fullmatch('[a-z0-9_]{1,70}',reason),'Lý do không hợp lệ.')
        fb['reason']=reason
    else:
        fb.pop('reason',None)
    fb.update(status=status)
    aggregate(row)
    snapshot(row)
    return fb

def fb_recent():
    records=[json.loads(file.read_text()) for file in sorted(STATE.glob('*.json'))[-24:]]
    return [dict(slot=r['slot'],**r['facebook']) for r in records if r.get('provider')=='split'
            and r['facebook']['status'] in ('submitted','unconfirmed','scheduled','attempting')]

def known(key):
    date_for(key)
    file=STATE/(key+'.json')
    require(file.exists(),'Chưa có lượt API trực tiếp cho khung này.')
    return json.loads(file.read_text())

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=['ready','check','plan','preflight','fb-stage','status','recent','fb-info','fb-reserve','fb-result','fb-recent'])
    parser.add_argument('key',nargs='?')
    parser.add_argument('extra',nargs='*')
    args=parser.parse_args()
    cmd,key=args.command,args.key
    STATE.mkdir(exist_ok=True,mode=0o700)
    with (STATE/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if cmd=='ready':
            show(connections())
        elif cmd=='check':
            ctx=credentials()
            api.yt_free(ctx,0,'')
            show({'youtube_verified':True,**POLICY})
        elif cmd=='fb-recent':
            show(fb_recent())
        elif cmd in ('fb-info','fb-reserve'):
            show(fb_prepare(key,cmd=='fb-reserve'))
        elif cmd=='fb-result':
            show(fb_result(key,*args.extra))
        elif cmd=='recent':
            for file in sorted(STATE.glob('*.json'))[-12:]:
                row=known(file.stem)
                if row['status'] not in ('published','not_sent'):
                    show(inspect(row))
        elif cmd=='status':
            show(inspect(known(key)))
        elif cmd=='fb-stage':
            show(facebook_only(key))
        else:
            row,post,_=build(key)
            unclaimed(row)
            if cmd=='preflight':
                when=timer(key)
                api.yt_free(credentials(),when,post['youtube_title'])
            show({'ok':True,'command':cmd,'live_submit':False,'slot':key,'target':row['intended_slot'],'sha256':row['sha256']})

if __name__=='__main__':
    os.umask(0o077)
    try:
        main()
    except Exception as exc:
        show({'ok':False,'error':message(exc)})
        sys.exit(1)
