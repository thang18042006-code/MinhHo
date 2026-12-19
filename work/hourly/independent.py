"""Windows/WSL2 production worker. Never invoked for production on GitHub-hosted runners."""
from datetime import datetime, timedelta
from pathlib import Path
from urllib.request import Request, build_opener
from urllib.parse import urlencode
import argparse, fcntl, json, os, re, shutil, sys, subprocess
import hourly as h
from hourly import api, require, Stop
from studio import editor, render, preview

ROOT=h.BASE.parents[1]
REPO='thang18042006-code/MinhHo'
WORKFLOW='studio-check.yml'
PERMIT='windows-youtube'
def slot(now):
    # Start at :20/:50 and allow at most 10 minutes of CI or local delay.
    now=now.astimezone(h.VN)
    start=now.replace(minute=20 if now.minute<50 else 50,second=0,microsecond=0)
    if not timedelta(0)<=now-start<timedelta(minutes=10):return None
    return (start+timedelta(minutes=40)).strftime(h.SLOT)

def eligible(run,key,version,now):
    # Prove the green test belongs to this exact interval, version, repository and branch.
    start=h.hour(key)-timedelta(minutes=40)
    check=start-timedelta(minutes=8)
    try:created=datetime.fromisoformat(run['created_at'])
    except (TypeError,KeyError,ValueError):return False
    return (bool(re.fullmatch('[a-f0-9]{40}',version)) and run.get('head_sha')==version
        and run.get('head_branch')=='main' and run.get('event')=='schedule'
        and run.get('path')=='.github/workflows/'+WORKFLOW and run.get('repository',{}).get('full_name')==REPO
        and run.get('display_title')==f'RSS {check.minute} * * * *'
        and run.get('conclusion')=='success' and run.get('status')=='completed'
        and run.get('run_attempt')==1 and created.tzinfo is not None
        and check<=created<=now and slot(now)==key)

def workflow_runs(version):
    require(bool(re.fullmatch('[0-9a-f]{40}',version)),'Mã phiên bản không hợp lệ.')
    url='https://api.github.com/repos/'+REPO+'/actions/workflows/'+WORKFLOW+'/runs?'+urlencode({'head_sha':version,'branch':'main','per_page':8})
    req=Request(url,headers={'Accept':'application/vnd.github+json','User-Agent':'Phim60S-read-only','Cache-Control':'no-cache'})
    try:
        with build_opener(api.NoRedirect()).open(req,timeout=15) as res:prop=json.loads(res.read(600000))
    except Exception:raise Stop('Chưa đọc được kết quả GitHub Actions. Không đăng.') from None
    return prop['workflow_runs']

def green_build(run,version):
    return (run.get('head_sha')==version and run.get('head_branch')=='main'
        and run.get('repository',{}).get('full_name')==REPO
        and run.get('path')=='.github/workflows/'+WORKFLOW
        and run.get('status')=='completed' and run.get('conclusion')=='success'
        and run.get('event') in ('push','schedule','workflow_dispatch')
        and run.get('run_attempt')==1 and type(run.get('id'))==int and run['id']>0)

def local_check():
    # Never execute any code taken from an API result.
    source=ROOT.parent/'source'
    require((ROOT/'revision').read_bytes()==(ROOT.parent/'revision').read_bytes(),'Bộ cài khác phiên bản.')
    for script in (source/'scripts/verify.py',ROOT/'work/hourly/check_sources.py'):
        result=subprocess.run([sys.executable,'-B',str(script)],cwd=script.parent,timeout=110)
        require(result.returncode==0,'Kiểm tra mã hoặc nguồn trên Windows chưa đạt.')

def latest(key):
    version=(ROOT/'revision').read_text().strip()
    runs=workflow_runs(version)
    now=h.now()
    if slot(now)!=key:return None
    for r in runs:
        if eligible(r,key,version,now):return r['id']
    # A late cron event must not be the clock for the Windows task.
    # Require a verified build of this exact commit and rerun checks locally.
    verified=next((r['id'] for r in runs if green_build(r,version)),None)
    if not verified:return None
    print(key,'Thiếu kết quả đúng giờ. Kiểm tra lại tại máy cho phiên bản',version[:12],flush=True)
    local_check()
    return verified if slot(h.now())==key else None

def permitted():
    h.p.enabled()
    require(api.secret(PERMIT)=={'channel':api.CHANNEL_ID,'revision':(ROOT/'revision').read_text().strip()},'Chưa bật máy này cho phiên bản hiện tại.')

def activate():
    version=(ROOT/'revision').read_text().strip()
    require(bool(re.fullmatch('[a-f0-9]{40}',version)),'Thiếu mã phiên bản.')
    require((ROOT/'tested').is_file() and (ROOT/'tested').read_text().strip()==version,'Chạy thử dựng video trước khi bật.')
    h.p.activate()
    api.save(PERMIT,{'channel':api.CHANNEL_ID,'revision':version})

def refresh():
    ctx=h.identify()
    for f in h.prior()[-12:]:
        r=h.get(f)
        if r.get('id') and r['status'] not in ('published','failed','time_mismatch'):h.verify(ctx,r)
    return ctx

def remote_history(ctx):
    page={}
    rows=[]
    for _ in range(3):
        playlist=api.wire(api.YT+'playlistItems',token=ctx['token'],params={'part':'contentDetails','playlistId':ctx['uploads'],'maxResults':50,**page})
        ids=[x['contentDetails']['videoId'] for x in playlist.get('items',[])]
        if ids:
            result=api.wire(api.YT+'videos',token=ctx['token'],params={'part':'snippet','id':','.join(ids)})
            for v in result.get('items',[]):
                sn=v['snippet']
                links=re.findall(r'https://[^\s<>]+',sn.get('description',''))
                for url in links or ['']:rows.append({'source':url,'youtube_title':sn['title']})
        if not playlist.get('nextPageToken'):break
        page={'pageToken':playlist['nextPageToken']}
    return rows

def metadata(d,story,pair):
    post=h.get(d/'post.json')
    refs=[x['host']+' · '+x['date'][:10]+'\n'+x['url'] for x in pair]
    hook=story['scenes'][0]['lines'][0]
    description=hook+'\n\n'+story['event']+'\n\nNguồn\n'+'\n'.join(refs)+"""

Video có dùng AI để biên tập, minh họa bằng đồ vật, nhạc gốc và giọng tổng hợp Piper vi_VN-vais1000-medium đã phối lại. VAIS-1000 (CC BY 4.0)
https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus
https://creativecommons.org/licenses/by/4.0/
#Phim60S #Shorts"""
    post.update(person=story['person'],event=story['event'],hook=hook,youtube_title=story['title']+' #Shorts',
        youtube_description=description,source=pair[0]['url'],source_date=pair[0]['date'][:10],trend_source=pair[1]['url'],trend_date=pair[1]['date'][:10])
    api.atomic(d/'post.json',post)

def compact(d):
    # Remove only our own intermediates. Never delete MP4, SRT, source notes or reservations in output/state.
    require(d.parent==h.BASE.parent and not d.is_symlink() and h.hour(d.name),'Sai thư mục dựng.')
    for k in ('frames','film','audio','assets','stills'):
        path=d/k
        if path.is_dir() and not path.is_symlink():shutil.rmtree(path)
    for path in (d/'boards').glob('*.mp4'):path.unlink()
    if (h.OUT/(d.name+'.mp4')).exists() and (d/'tmp/news.mp4').exists():
        if (h.OUT/(d.name+'.mp4')).read_bytes()==(d/'tmp/news.mp4').read_bytes():(d/'tmp/news.mp4').unlink()

def produce(key,run_id):
    require(type(run_id)==int and run_id>0,'Thiếu CI.')
    require(not os.environ.get('GITHUB_ACTIONS'),'Chỉ dựng hoặc đăng trên máy riêng.')
    require(shutil.disk_usage(ROOT).free>4*1024**3,'Còn dưới 4 GiB. Giữ nguyên toàn bộ thành phẩm, dừng dựng.')
    prior=h.p.history()+[h.get(p) for p in h.prior()]
    permitted()
    ctx=refresh()
    api.yt_free(ctx,h.check_window(key),'')
    prior.extend(remote_history(ctx))
    pair,story,review=editor.draft(h.now(),prior)
    h.check_window(key)
    d=Path(h.init(key)['folder'])
    try:
        metadata(d,story,pair)
        evidence={'articles':[{k:v for k,v in x.items() if k!='body'} for x in pair],'story':story,'review':review,'run':run_id}
        api.atomic(d/'ref/sources.json',evidence)
        measurements=render.render(d,story,h.style(key))
        packed=h.pack(key)
        editor.validate(story,pair,prior,h.now())
        post=h.get(d/'post.json')
        require(all(review.get(k) is True for k in editor.REVIEW['properties']) and packed['sha256']==post['sha256'],'Kiểm tra biên tập chưa đạt.')
        post.update(qc=measurements,review_type='local_model_and_media_checks',reviewed=True)
        api.atomic(d/'post.json',post)
        h.unique(h.build(key)[0])
        permitted()
        h.process(key,False)
        permitted()
        row=h.process(key,True)
        return {k:row.get(k) for k in ('slot','style','status','error','url','publish_at')}
    finally:compact(d)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['activate','stop','tick','preview','status','ready'])
    action=parser.parse_args().action
    require(not os.environ.get('GITHUB_ACTIONS'),'Chỉ chạy trong môi trường cục bộ.')
    if action=='stop':
        (api.ACCESS/(PERMIT+'.json')).unlink(missing_ok=True)
        (api.ACCESS/'enabled.json').unlink(missing_ok=True)
        print('Đã khóa lượt tiếp theo. Giữ nguyên lịch đã gửi.')
        return
    with (h.p.STATE/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        if action=='activate':
            activate()
            print('Đã bật đăng cho Phim 60S. Chỉ một máy được bật.')
        elif action=='ready':
            ctx=h.p.credentials(False)
            api.yt_free(ctx,0,'')
            print('Đã xác nhận @60giayss. Không gửi video.')
        elif action=='status':
            if (api.ACCESS/(PERMIT+'.json')).is_file():refresh()
            for file in h.prior()[-6:]:
                r=h.get(file)
                h.p.show({k:r.get(k) for k in ['slot','status','url','error']})
        elif action=='preview':
            key=h.nextkey(h.now())
            # Preview stays in its own workspace and can never reserve a live slot.
            require(ROOT.name=='preview' and not api.ACCESS.exists(),'Cần dùng thư mục thử riêng.')
            d,quality=preview.equipment_check(key)
            compact(d)
            h.p.show({'status':'preview_only','qc':quality})
        else:
            key=slot(h.now())
            if not key or (h.STATE/(key+'.json')).exists() or (h.BASE.parent/key).exists():return
            flag=h.STATE/(key+'.started')
            if flag.exists():return
            permitted()
            run_id=latest(key)
            if not run_id:
                print(key,'Đang chờ CI đúng phiên bản, đúng khung.')
                return
            with flag.open('x') as f:f.write(str(run_id))
            print(key,'CI',run_id,flush=True)
            result=produce(key,run_id)
            h.p.show(result)
            if result.get('status') not in ('scheduled','published'):sys.exit(1)
if __name__=='__main__':
    try:main()
    except Exception as e:
        print(h.p.message(e))
        sys.exit(1)
