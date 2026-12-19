import hashlib,json,os,shutil,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlsplit,parse_qs
import platform_api as a, publish as p, connect as c
from slot_key import for_run, SLOTS
from datetime import datetime
KEY='20300101-1400'
T=int(p.date_for(KEY).timestamp())

class Simulated(unittest.TestCase):
    def setUp(self):
        td=tempfile.TemporaryDirectory(dir=p.DAILY)
        self.addCleanup(td.cleanup)
        self.base=Path(td.name)
        self.video=p.OUT/'phim-20261219-1130.mp4'
        self.real=p.WORK/'20261219-1130/post.json'
        for obj,attrs in [(p,dict(STATE=self.base/'state',WORK=self.base,LOG=self.base/'log',OUT=self.base)),
                          (a,dict(ACCESS=self.base/'access'))]:
            st=patch.multiple(obj,**attrs);st.start();self.addCleanup(st.stop)
        p.LOG.write_text('')
        (p.WORK/KEY).mkdir()
        p.STATE.mkdir()
        self.events=[]
        self.mode=''
        self.yid='aaaaaaaaaaa'
        self.fb='10009'
        self.patch(a,'wire',side_effect=self.wire)
        self.patch(p.time,'sleep')
        self.patch(a.time,'time',return_value=T-3600)
        self.post={'slot':KEY,'film':'Film','original':'Original','hook':'Film?','category':'doi_song','reviewed':True,
            'source':'https://test.com/1','trend_source':'https://test.com/2','trend_date':'2030-01-01',
            'made_for_kids':False,'sha256':hashlib.sha256(b'mp4').hexdigest()}
        for k in p.FNS:
            self.post[k+'_title']='Film'
            self.post[k+'_description']='giọng AI https://test.com/1'
        self.write_post()

    def patch(self,obj,name,**kw):
        st=patch.object(obj,name,**kw);self.addCleanup(st.stop);return st.start()

    def write_post(self):
        (p.WORK/KEY/'post.json').write_text(json.dumps(self.post))

    def wire(self,url,**kw):
        self.events.append((url,kw))
        pr=kw.get('params',{})
        if url==a.TOKEN:
            return {'access_token':'access','refresh_token':'refresh','scope':a.SCOPE}
        if url==a.YT+'channels':
            if pr.get('mine'):
                return {'items':[{'id':a.CHANNEL_ID,'snippet':{'title':'Phim 60S','customUrl':a.HANDLE},
                    'contentDetails':{'relatedPlaylists':{'uploads':'UUtest'}}}]}
            return {'items':[{'id':'wrong' if self.mode=='wrong' else a.CHANNEL_ID}]}
        if url==a.YT+'playlistItems':
            return {'items':[{'contentDetails':{'videoId':'old'}}]} if self.mode=='conflict' else {'items':[]}
        if url==a.YT+'videos':
            if pr.get('part')=='snippet':
                return {'items':[{'id':v,'snippet':{'channelId':a.CHANNEL_ID if self.mode!='unrelated' else 'other'}} for v in pr['id'].split(',')]}
            return {'items':[{'snippet':{'title':'old','channelId':a.CHANNEL_ID},'status':
                {'privacyStatus':'public'} if self.mode=='live' else
                {'privacyStatus':'private','publishAt':p.date_for(KEY).isoformat()}}]}
        if url==a.GRAPH+'me':
            return {'id':'invalid' if self.mode=='wrong_fb' else a.PAGE,'name':'Phim 60S'}
        if url==a.GRAPH+'me/permissions':
            return {'data':[{'permission':k,'status':'granted'} for k in a.PERMS if self.mode!='missing']}
        if url==a.GRAPH+'me/accounts':
            return {'data':[{'id':a.PAGE,'access_token':'fake_page','tasks':['CREATE_CONTENT']}]}
        if url==a.GRAPH+a.PAGE+'/scheduled_posts':
            return {'data':[{'id':'test','scheduled_publish_time':T}]} if self.mode=='busy' else {'data':[]}
        if url.startswith('https://www.googleapis.com/upload/') and kw.get('location'):
            return 'https://www.googleapis.com/upload/youtube/v3/videos?session=test'
        if url.endswith('session=test'):
            if self.mode=='timeout':
                raise TimeoutError('private text')
            return {'id':self.yid}
        if url==a.GRAPH+a.PAGE+'/video_reels':
            if kw['form']['upload_phase']=='start':
                return {'video_id':self.fb,'upload_url':'https://rupload.facebook.com/video-upload/'+self.fb}
            return {'success':True}
        if url.startswith('https://rupload.facebook.com/'):
            return {'success':True}
        if url==a.GRAPH+self.fb:
            phase={'publish_status':'published' if self.mode=='live' else 'scheduled','publish_time':T+(60 if self.mode=='mismatch' else 0)}
            return {'status':{'publishing_phase':phase}}
        self.fail('Unexpected URL')

    def connect(self):
        data=c.start_google({'client_id':'test.apps.googleusercontent.com','client_secret':'dummy'})
        parsed=parse_qs(urlsplit(data['redirect']).query)
        self.assertNotIn('client_secret',parsed)
        self.assertEqual(parsed['code_challenge_method'],['S256'])
        args={'state':parsed['state'],'code':['fake']}
        c.finish_google(args)
        with self.assertRaises(a.Stop):
            c.finish_google(args)
        with self.assertRaises(a.Stop):
            c.action('/facebook',{'user_token':'x'*30})
        self.assertFalse((a.ACCESS/'facebook.json').exists())
        c.action('/enable',{})
        self.assertEqual((a.ACCESS/'youtube.json').stat().st_mode & 0o777,0o600)
        self.assertTrue(all(p.connections().values()))

    def run_slot(self):
        with patch.object(p,'validate_video',return_value=b'mp4'), patch.object(p,'timer',return_value=T):
            return p.submit(KEY)

    def test_all_hours(self):
        self.assertEqual(list(SLOTS.values()),['0730','1130','1400','1700','2000','2200'])
        for h,slot in SLOTS.items():
            self.assertEqual(for_run(datetime(2030,1,1,h,0,tzinfo=p.VN)),'20300101-'+slot)
        self.assertEqual(datetime.fromtimestamp(T,p.VN).hour,14)
        with self.assertRaises(a.Stop):
            p.date_for('20300101-1930')
        with self.assertRaises(a.Stop):
            p.timer(KEY)
        with self.assertRaises(a.Stop):
            a.check_time(T-3500)

    def test_real_file_local_only(self):
        if not self.video.exists():
            self.skipTest('Reference MP4 not present')
        for ext in ['.mp4','.txt','.srt']:
            shutil.copyfile(self.video.with_suffix(ext),p.OUT/('phim-'+KEY+ext))
        self.post.update(json.loads(self.real.read_text()))
        self.post['source']='https://movies.disney.com/avengers-doomsday'
        self.post['sha256']=hashlib.sha256(self.video.read_bytes()).hexdigest()
        self.write_post()
        self.assertEqual(p.build(KEY)[2],self.video.read_bytes())
        self.assertFalse(self.events)

    def mock_facebook(self,key=KEY,when=T):
        info=p.fb_prepare(key)
        self.assertEqual(info['page'],a.PAGE)
        self.assertTrue(p.fb_prepare(key,True)['reserved'])
        with self.assertRaises(a.Stop):
            p.fb_prepare(key,True)
        return p.fb_result(key,'scheduled','fake-job-'+key,'fake-req-'+key,'-',str(when))
    def test_split_and_repeat(self):
        self.connect()
        asked=self.run_slot()
        self.assertEqual(asked['youtube']['status'],'scheduled')
        self.assertEqual(asked['facebook']['status'],'pending_check')
        self.assertEqual(p.history()[0],p.known(KEY))
        yt=next(kw['obj'] for url,kw in self.events if kw.get('location'))
        self.assertEqual(yt['status']['privacyStatus'],'private')
        self.assertTrue(yt['status']['containsSyntheticMedia'])
        self.assertEqual(yt['status']['publishAt'],'2030-01-01T07:00:00Z')
        with patch.object(p,'validate_video',return_value=b'mp4'),patch.object(p,'timer',return_value=T):
            row=self.mock_facebook()
        self.assertEqual(row['provider'],'upload-post')
        self.assertEqual(p.known(KEY)['status'],'scheduled')
        with self.assertRaises(a.Stop):
            self.run_slot()
        self.mode='live'
        p.inspect(p.known(KEY))
        p.fb_result(KEY,'published','fake-job-'+KEY,'fake-req-'+KEY,'12345')
        self.assertEqual(p.known(KEY)['status'],'published')
        self.assertEqual(len(p.history()),1)
        self.assertEqual(len([k for u,k in self.events if k.get('raw')]),1)
        self.assertFalse(any('facebook.com' in u for u,k in self.events))
        c.action('/pause',{})
        self.assertFalse(p.connections()['enabled'])

    def test_zero_quota_facebook(self):
        self.connect()
        self.run_slot()
        p.fb_result(KEY,'not_sent','-','-','-','-','no_free_quota')
        row=p.known(KEY)
        self.assertEqual(row['youtube']['status'],'scheduled')
        self.assertEqual(row['facebook']['status'],'not_sent')
        self.assertEqual(row['facebook']['reason'],'no_free_quota')
        with self.assertRaises(a.Stop):
            p.fb_result(KEY,'scheduled','fake-job','fake-request','-',str(T))

    def test_youtube_expiry_does_not_block_facebook(self):
        self.connect()
        with patch.object(a,'youtube',side_effect=a.Stop('invalid_grant')):
            row=self.run_slot()
        self.assertEqual(row['youtube']['status'],'not_sent')
        with patch.object(p,'validate_video',return_value=b'mp4'),patch.object(p,'timer',return_value=T):
            self.assertEqual(self.mock_facebook()['status'],'scheduled')
        self.assertFalse(any(k.get('raw') for u,k in self.events))

    def test_six_runs_one_day(self):
        self.connect()
        for i,(hour,suffix) in enumerate(SLOTS.items()):
            key='20300101-'+suffix
            self.yid=str(i+1)*11
            self.fb=str(10000+i)
            when=int(p.date_for(key).timestamp())
            data=('simulated-'+key).encode()
            post={**self.post,'slot':key,'film':'Film '+key,'original':'Title '+key,
                  'sha256':hashlib.sha256(data).hexdigest()}
            (p.WORK/key).mkdir(exist_ok=True)
            (p.WORK/key/'post.json').write_text(json.dumps(post))
            now=datetime(2030,1,1,hour,29,tzinfo=p.VN)
            class Clock(datetime):
                @classmethod
                def now(cls,tz=None):
                    return now
            def simulated(url,**args):
                if url==a.YT+'videos':
                    return {'items':[{'snippet':{'channelId':a.CHANNEL_ID}, 'status':{
                        'privacyStatus':'private','publishAt':p.date_for(key).isoformat()}}]}
                if url==a.GRAPH+self.fb:
                    return {'status':{'publishing_phase':{'publish_status':'scheduled','publish_time':when}}}
                return self.wire(url,**args)
            with patch.object(p,'datetime',Clock),patch.object(a.time,'time',return_value=now.timestamp()),patch.object(a,'wire',side_effect=simulated),patch.object(p,'validate_video',return_value=data):
                row=p.submit(key)
                self.mock_facebook(key,when)
                row=p.known(key)
                self.assertEqual(row['status'],'scheduled')
                self.assertEqual(row['youtube']['timestamp'],when)
                self.assertEqual(row['facebook']['timestamp'],when)
                with self.assertRaises(a.Stop):
                    p.submit(key)
        self.assertEqual(len(p.history()),6)
        self.assertEqual(len([k for u,k in self.events if k.get('raw')]),6)
        self.assertFalse(any('facebook.com' in url for url,_ in self.events))
        self.assertEqual(len(set(r['sha256'] for r in p.history())),6)

    def test_different_owner(self):
        self.mode='unrelated'
        with self.assertRaises(a.Stop):
            a.yt_identity('dummy')
        with self.assertRaises(a.Stop):
            a.yt_identity('dummy','wrong')

    def test_popup_and_renewal(self):
        import google_window as google
        self.addCleanup(google.pending.clear)
        google.accept({'client_id':'1000-test.apps.googleusercontent.com','client_secret':'dummy' * 3})
        google.finish('sample')
        self.assertEqual(google.pending,{})
        self.assertEqual(a.secret('youtube')['id'],a.CHANNEL_ID)
        google.renew()
        self.assertNotIn('refresh_token',google.pending)
        self.assertEqual(google.pending['client_id'],'1000-test.apps.googleusercontent.com')
        self.assertFalse(p.connections()['enabled'])
        google.finish('sample2')
        self.assertEqual(google.pending,{})
        self.assertFalse(any(k.get('raw') for u,k in self.events))

    def test_bad_oauth(self):
        with self.assertRaises(a.Stop):
            c.finish_google({'state':['bad']})
        self.mode='missing'
        with self.assertRaises(a.Stop):
            a.page_from_user('test')
    def test_unauthorized(self):
        self.assertEqual(self.run_slot()['status'],'not_sent')
        self.assertFalse(self.events)
    def test_validates_destinations(self):
        self.connect()
        for mode in ('wrong','conflict'):
            self.mode=mode
            with self.assertRaises(a.Stop):
                a.yt_free(p.credentials(),T,self.post['youtube_title'])
        self.assertFalse(any(k.get('raw') for u,k in self.events))
    def test_time_mismatch(self):
        self.connect()
        self.run_slot()
        with patch.object(p,'validate_video',return_value=b'mp4'),patch.object(p,'timer',return_value=T):
            with self.assertRaises(a.Stop):
                self.mock_facebook(KEY,T+60)
        self.assertEqual(p.known(KEY)['facebook']['status'],'attempting')
    def test_no_retry_on_uncertainty(self):
        self.connect()
        self.mode='timeout'
        result=self.run_slot()
        self.assertEqual(result['youtube']['status'],'uncertain')
        self.assertEqual(result['facebook']['status'],'pending_check')
        self.assertNotIn('private text',p.LOG.read_text())
        with self.assertRaises(a.Stop):
            self.run_slot()
    def test_old_video_and_review(self):
        p.LOG.write_text(json.dumps({'slot':'20261218-2000','original':'Original'}))
        with self.assertRaises(a.Stop):
            self.run_slot()
        self.post['reviewed']=False
        self.write_post()
        with self.assertRaises(a.Stop):
            self.run_slot()
        self.assertFalse(self.events)
    def test_block_unsafe_upload(self):
        ctx={'token':'dummy'}
        with patch.object(a,'wire',return_value='https://example.org/youtube/v3/videos') as call:
            with self.assertRaises(a.Stop):
                a.put_yt(ctx,T,self.post,b'dummy',dict)
            self.assertEqual(call.call_count,1)
        with patch.object(a,'wire',return_value={'video_id':'55','upload_url':'https://example.org/55'}) as call:
            with self.assertRaises(a.Stop):
                a.put_fb(ctx,T,self.post,b'dummy',dict)
            self.assertEqual(call.call_count,1)

if __name__=='__main__':
    unittest.main()
