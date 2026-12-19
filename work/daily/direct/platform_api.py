"""Direct publication. Only use trusted API origins. Never log tokens, error bodies or upload URLs."""
import json, os, re, socket, tempfile, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError, URLError

BASE = Path(__file__).resolve().parent
ACCESS = BASE.parents[1] / '.phim60s-access'
YT = 'https://youtube.googleapis.com/youtube/v3/'
TOKEN = 'https://oauth2.googleapis.com/token'
GRAPH = 'https://graph.facebook.com/v27.0/'
HANDLE = '@60giayss'
CHANNEL_ID = 'UCjCCIszO8Ugosy3927DLXWw'
PAGE = '1435839252956318'
SCOPE = ' '.join('https://www.googleapis.com/auth/youtube.'+s for s in ('upload','readonly'))
PERMS = {'pages_manage_posts','pages_read_engagement','pages_show_list'}
YT_HOSTS = {'www.googleapis.com', 'youtube.googleapis.com'}
HOSTS = YT_HOSTS | {'oauth2.googleapis.com', 'graph.facebook.com', 'rupload.facebook.com'}

class Stop(Exception):
    """Only safe messages suitable for display."""
def require(ok, msg):
    if not ok:
        raise Stop(msg)

def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd, tmp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'w') as f:
            json.dump(data,f,ensure_ascii=False)
            f.write('\n')
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        Path(tmp).unlink(missing_ok=True)

def secret(name):
    f=ACCESS/(name+'.json')
    require(f.is_file(), 'Thiếu kết nối '+name)
    require(not f.is_symlink() and not f.stat().st_mode & 0o077,'Kiểm tra quyền tệp kết nối.')
    return json.loads(f.read_text())

def save(name, data):
    ACCESS.mkdir(mode=0o700,exist_ok=True)
    require(not ACCESS.is_symlink() and not ACCESS.stat().st_mode & 0o077,'Cần thư mục riêng tư.')
    atomic(ACCESS/(name+'.json'), data)

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None
OPENER=build_opener(NoRedirect())
def wire(url, **kw):
    # Never repeat POST, PUT, refresh-token exchange or a media transfer.
    if kw.get('method','GET')!='GET' or not url.startswith(YT):
        return _wire(url,**kw)
    for attempt in range(3):
        try:return _wire(url,**kw)
        except Stop as exc:
            if attempt==2 or not re.match(r'^(?:youtube\.googleapis\.com HTTP (?:500|502|503|504)\b|Không đọc được phản hồi từ youtube\.googleapis\.com$)',str(exc)):raise
            time.sleep(2**attempt)

def _wire(url, *, token=None, method='GET', params=None, form=None, obj=None, raw=None,
         extra=None, location=False, oauth=False):
    origin=urlsplit(url)
    require(origin.scheme=='https' and origin.netloc in HOSTS,'Địa chỉ API không hợp lệ.')
    if params:
        url+='?'+urlencode(params)
    headers={'Accept':'application/json', **(extra or {})}
    if token:
        headers['Authorization']=('OAuth ' if oauth else 'Bearer ')+token
    if form is not None:
        raw=urlencode(form).encode()
        headers['Content-Type']='application/x-www-form-urlencoded'
    if obj is not None:
        raw=json.dumps(obj,ensure_ascii=False).encode()
        headers['Content-Type']='application/json; charset=UTF-8'
    try:
        req=Request(url,data=raw,headers=headers,method=method)
        with OPENER.open(req, timeout=110 if raw and len(raw)>100000 else 25) as response:
            if location:
                return response.headers.get('Location','')
            result=json.load(response)
            require(isinstance(result,dict) and 'error' not in result,'API chưa xác nhận.')
            return result
    except HTTPError as e:
        detail=''
        try:
            error=json.loads(e.read(16384))['error']
            if isinstance(error,dict):
                detail=str((error.get('errors') or [{}])[0].get('reason') or error.get('code',''))
            else:
                detail=str(error)
            if not re.fullmatch('[a-zA-Z0-9_.-]{1,55}',detail):
                detail=''
        except Exception:
            detail=''
        finally:
            e.close()
        raise Stop(f'{origin.hostname} HTTP {e.code} {detail}'.strip()) from None
    except (OSError, URLError, socket.timeout, ValueError):
        raise Stop('Không đọc được phản hồi từ '+origin.hostname) from None

def google_tokens(form):
    try:result=wire(TOKEN,method='POST',form=form)
    except Stop as exc:
        if form.get('grant_type')=='refresh_token' and str(exc).endswith(' invalid_grant'):
            raise Stop('Google từ chối làm mới quyền (invalid_grant). Cần chủ kênh kết nối lại YouTube. Giữ nguyên kho và lịch đã gửi.') from None
        raise
    require(result.get('access_token'),'Thiếu mã truy cập Google.')
    if 'scope' in result:
        require(set(SCOPE.split())<=set(result['scope'].split()),'Chọn đủ hai quyền đọc và tải lên YouTube.')
    return result

def yt_identity(token, pinned=None):
    mine=wire(YT+'channels',token=token,params={'part':'snippet,contentDetails','mine':'true'}).get('items',[])
    require(len(mine)==1,'Cần chọn duy nhất kênh Phim 60S.')
    row=mine[0]
    cid=row.get('id')
    handle=row.get('snippet',{}).get('customUrl','').strip()
    require(cid and (not pinned or cid==pinned),'ID kênh YouTube đã thay đổi.')
    require(cid==CHANNEL_ID,'ID kênh không khớp. ID mà Google trả về là '+str(cid)[:25])
    found=wire(YT+'channels',token=token,params={'part':'id','forHandle':HANDLE}).get('items',[])
    require(len(found)==1 and found[0].get('id')==cid and handle.casefold()==HANDLE.casefold(),
            'Tên người dùng không khớp mã cố định của Phim 60S.')
    if not pinned:
        prior={'dL2AmeUxWIY','-lBClPfoUHs'}
        rows=wire(YT+'videos',token=token,params={'part':'snippet','id':','.join(sorted(prior))}).get('items',[])
        confirmed={r.get('id') for r in rows if r.get('snippet',{}).get('channelId')==cid}
        require(confirmed==prior,'Chưa xác minh được chủ sở hữu của hai video trước.')
    return {'token':token,'id':cid,'uploads':row['contentDetails']['relatedPlaylists']['uploads']}

def youtube():
    saved=secret('youtube')
    data=google_tokens({k:saved[k] for k in ('client_id','client_secret','refresh_token')} |
                       {'grant_type':'refresh_token'})
    ctx=yt_identity(data['access_token'],saved['id'])
    if data.get('refresh_token'):
        save('youtube',{**saved,'refresh_token':data['refresh_token']})
    return ctx

def fb_get(path,token,**params):
    return wire(GRAPH+path,token=token,params=params)

def fb_identity(token):
    row=fb_get('me',token,fields='id,name')
    require(row.get('id')==PAGE and row.get('name','').strip().casefold()=='phim 60s',
            'Sai Trang, chỉ chấp nhận Phim 60S 1435839252956318.')
    return {'token':token,'id':PAGE}

def page_from_user(user):
    scopes=fb_get('me/permissions',user,limit=100)['data']
    missing=PERMS-{p['permission'] for p in scopes if p['status']=='granted'}
    require(not missing,'Thiếu quyền Meta '+', '.join(sorted(missing)))
    after={}
    for _ in range(10):
        result=fb_get('me/accounts',user,fields='id,name,tasks,access_token',limit=100,**after)
        for row in result['data']:
            if row['id']==PAGE:
                require(any(t=='CREATE_CONTENT' or t.endswith('_CREATE_CONTENT') for t in row.get('tasks',[])),
                        'Tài khoản cần quyền tạo nội dung trên Phim 60S.')
                require(row.get('access_token'),'Meta chưa trả quyền Trang.')
                return fb_identity(row['access_token'])
        paging=result.get('paging',{})
        if not paging.get('next'):
            break
        after={'after':paging['cursors']['after']}
    raise Stop('Hãy chọn Phim 60S khi cấp quyền cho ứng dụng Meta.')

def facebook():
    return fb_identity(secret('facebook')['token'])

def timestamp(value):
    if str(value).isdigit():
        return int(value)
    if value:
        return int(datetime.fromisoformat(str(value)).timestamp())
    return None

def yt_free(ctx,when,title):
    token=ctx['token']
    page={}
    for _ in range(3):
        feed=wire(YT+'playlistItems',token=token,
            params={'part':'contentDetails','playlistId':ctx['uploads'],'maxResults':50,**page})
        ids=[row['contentDetails']['videoId'] for row in feed.get('items',[])]
        if ids:
            data=wire(YT+'videos',token=token,params={'part':'status,snippet','id':','.join(ids),'maxResults':50})
            for row in data.get('items',[]):
                when_set=timestamp(row.get('status',{}).get('publishAt'))
                require(not when_set or abs(when_set-when)>=60,'YouTube đã có lịch ở khung này.')
                require(row['snippet']['title'].strip().casefold()!=title.casefold(),'YouTube đã có tiêu đề này.')
        if not feed.get('nextPageToken'):
            break
        page={'pageToken':feed['nextPageToken']}

def fb_free(ctx,when):
    cursor={}
    for _ in range(10):
        items=fb_get(PAGE+'/scheduled_posts',ctx['token'],fields='id,scheduled_publish_time',limit=100,**cursor)
        for row in items['data']:
            planned=timestamp(row.get('scheduled_publish_time'))
            require(planned and abs(planned-when)>=60,'Trang có bài trùng giờ hoặc giờ hẹn chưa rõ.')
        if not items.get('paging',{}).get('next'):
            return
        cursor={'after':items['paging']['cursors']['after']}
    raise Stop('Chưa đọc hết lịch Trang.')

def check_time(when):
    require(when-time.time()>660,'Còn không quá 11 phút, bỏ qua gửi để tránh đăng sai giờ.')

def put_yt(ctx,when,post,video,record):
    check_time(when)
    require(ctx.get('token'), 'Thiếu quyền YouTube.')
    token=ctx['token']
    payload={'snippet':{'title':post['youtube_title'],'description':post['youtube_description'],
                          'categoryId':'1','defaultLanguage':'vi','defaultAudioLanguage':'vi'},
             'status':{'privacyStatus':'private','publishAt':datetime.fromtimestamp(when, timezone.utc).isoformat().replace('+00:00','Z'),
                       'selfDeclaredMadeForKids':False,'containsSyntheticMedia':True}}
    url=wire('https://www.googleapis.com/upload/youtube/v3/videos',method='POST', token=token,
             params={'uploadType':'resumable','part':'snippet,status','notifySubscribers':'false'},
             extra={'X-Upload-Content-Length':str(len(video)),'X-Upload-Content-Type':'video/mp4'},
             obj=payload,location=True)
    dest=urlsplit(url)
    require(dest.scheme=='https' and dest.netloc in YT_HOSTS and 'youtube/v3/videos' in dest.path,
            'YouTube chưa trả địa chỉ tải hợp lệ.')
    check_time(when)
    result=wire(url,method='PUT',token=token,raw=video,extra={'Content-Type':'video/mp4'})
    vid=result.get('id','')
    require(re.fullmatch('[a-zA-Z0-9_-]{11}',vid),'YouTube chưa xác nhận ID.')
    record(status='submitted',id=vid)
    return vid

def put_fb(ctx,when,post,video,record):
    check_time(when)
    endpoint=GRAPH+PAGE+'/video_reels'
    token=ctx['token']
    start=wire(endpoint,method='POST',token=token,form={'upload_phase':'start'})
    vid=str(start.get('video_id',''))
    require(vid.isdigit(),'Meta chưa cấp mã video.')
    record(status='initialized',id=vid)
    url=start.get('upload_url','')
    loc=urlsplit(url)
    require(loc.scheme=='https' and loc.netloc=='rupload.facebook.com' and loc.path.endswith('/'+vid),
            'Meta chưa trả địa chỉ tải hợp lệ.')
    sent=wire(url,method='POST',token=token,oauth=True,raw=video,
              extra={'Content-Type':'application/octet-stream','offset':'0','file_size':str(len(video))})
    require(sent.get('success') is True,'Meta chưa xác nhận tải video.')
    check_time(when)
    result=wire(endpoint,method='POST',token=token,
        form={'upload_phase':'finish','video_id':vid,'video_state':'SCHEDULED','scheduled_publish_time':when,
              'title':post['facebook_title'],'description':post['facebook_description'],'is_ai_generated':'true'})
    require(result.get('success') is True,'Meta chưa xác nhận yêu cầu hẹn giờ.')
    record(status='submitted',id=vid)
    return vid

def status_yt(ctx,vid,when):
    data=wire(YT+'videos',token=ctx['token'],params={'id':vid,'part':'snippet,status'})
    rows=data.get('items',[])
    if not rows:
        return {'status':'unconfirmed'}
    require(rows[0]['snippet']['channelId']==ctx['id'],'ID kênh trả về không khớp.')
    st=rows[0]['status']
    if st.get('uploadStatus') in ('failed','rejected','deleted'):
        return {'status':'failed','reason':st.get('failureReason') or st.get('rejectionReason') or st['uploadStatus']}
    if st.get('privacyStatus')=='public':
        return {'status':'published','url':'https://www.youtube.com/shorts/'+vid}
    if st.get('privacyStatus')=='private' and st.get('publishAt'):
        actual=timestamp(st['publishAt'])
        return {'status':'scheduled' if actual==when else 'time_mismatch','timestamp':actual}
    return {'status':'unconfirmed'}

def status_fb(ctx,vid,when):
    st=fb_get(vid,ctx['token'],fields='status')['status']
    phase=st.get('publishing_phase',{})
    if st.get('video_status') in ('error','expired','upload_failed') or phase.get('publish_status')=='error' or any(
            st.get(p,{}).get('status')=='error' for p in ('uploading_phase','publishing_phase','processing_phase')):
        return {'status':'failed'}
    if phase.get('publish_status')=='published':
        return {'status':'published','url':'https://www.facebook.com/reel/'+vid}
    if phase.get('publish_status')=='scheduled' and phase.get('publish_time'):
        actual=timestamp(phase['publish_time'])
        return {'status':'scheduled' if actual==when else 'time_mismatch','timestamp':actual}
    return {'status':'unconfirmed'}
