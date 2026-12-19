import unittest,tempfile,io,json,sys
from pathlib import Path
from datetime import datetime,timedelta
from unittest.mock import patch,MagicMock
from urllib.error import HTTPError
import hourly as h
class Hourly(unittest.TestCase):
    key='yt-20300102-0000'
    def setUp(self):
        td=tempfile.TemporaryDirectory(dir=h.BASE)
        self.addCleanup(td.cleanup)
        self.base=Path(td.name)
        self.ctx=dict(id=h.api.CHANNEL_ID,token='dummy')
        self.when=h.hour(self.key)
        self.row=dict(slot=self.key,status='prepared',sha256='a',youtube_title='Ví dụ',event='Mới',trend_source='https://example.org',publish_at=self.when.isoformat())
        self.post=dict(youtube_title=self.row['youtube_title'],youtube_description='Giọng AI')
        for obj,sets in [(h,dict(BASE=self.base,STATE=self.base/'state',now=lambda:self.when-timedelta(minutes=40),identify=lambda:self.ctx)),(h.p,dict(history=lambda:[])),(h.api,dict(yt_free=MagicMock(),OPENER=MagicMock(),wire=MagicMock()))]:
            m=patch.multiple(obj,**sets);m.start();self.addCleanup(m.stop)
        h.STATE.mkdir()
        self.vid='A123456789b'
    def test_midnight(self):
        self.assertEqual(h.nextkey(h.now()),self.key)
        self.assertEqual(h.check_window(self.key),int(self.when.timestamp()))
        for delta in [0,1,-1,-9,-61]:
            with patch.object(h,'now',return_value=self.when+timedelta(minutes=delta)),patch.object(h.api.time,'time',return_value=(self.when+timedelta(minutes=delta)).timestamp()):
                with self.assertRaises(h.Stop):h.check_window(self.key)
        for x in [None,'20300102-0000','yt-20300102-2305','yt-20300102-2400','yt-20301302-0000']:
            with self.assertRaises(h.Stop):h.hour(x)
        for i in range(48):
            t=self.when+timedelta(minutes=30*i)
            for advance in [31,40,48]:
                key=h.nextkey(t-timedelta(minutes=advance))
                self.assertEqual(key,t.strftime(h.SLOT))
                self.assertEqual(h.style(key),'whiteboard' if i%2 else 'vox_lowpoly')
        self.assertEqual(h.nextkey(self.when-timedelta(minutes=10)),'yt-20300102-0030')
    def test_protocol(self):
        url='https://www.googleapis.com/upload/youtube/v3/videos?session=mock'
        h.api.wire.return_value=url
        class Resp(io.BytesIO):pass
        h.api.OPENER.open.side_effect=[HTTPError(url,308,'resume',{'Range':'bytes=0-4194303'},None), Resp(json.dumps(dict(id=self.vid)).encode())]
        res=h.upload(self.ctx,int(self.when.timestamp()),self.post,b'4'*(4*1024**2+101))
        self.assertEqual(res,self.vid)
        self.assertEqual(h.api.wire.call_args.kwargs['obj']['status'],dict(privacyStatus='private',publishAt='2030-01-01T17:00:00Z',selfDeclaredMadeForKids=False,containsSyntheticMedia=True))
        self.assertEqual(h.api.OPENER.open.call_count,2)
    def test_wrong_host(self):
        h.api.wire.return_value='https://example.org/upload/youtube/v3/videos'
        with self.assertRaises(h.Stop):h.upload(self.ctx,int(self.when.timestamp()),self.post,b'abc')
        h.api.OPENER.open.assert_not_called()
    def test_publication(self):
        v={'id':self.vid,'snippet':{'title':self.post['youtube_title'],'channelId':h.api.CHANNEL_ID},'status':{'privacyStatus':'private','publishAt':self.when.isoformat(),'uploadStatus':'uploaded'}}
        h.api.wire.return_value={'items':[v]}
        with patch.object(h,'build',return_value=(self.row,self.post,b'abc')),patch.object(h,'upload',return_value=self.vid) as upload:
            self.assertEqual(h.process(self.key,False)['live_submit'],False)
            upload.assert_not_called()
            self.assertEqual(h.process(self.key,True)['status'],'scheduled')
            with self.assertRaises(h.Stop):h.process(self.key,True)
            upload.assert_called_once()
        v['status']['publishAt']=(self.when+timedelta(hours=1)).isoformat()
        self.assertEqual(h.verify(self.ctx,self.row)['status'],'time_mismatch')
        v['status'].update(privacyStatus='public',uploadStatus='processed')
        self.assertEqual(h.verify(self.ctx,self.row)['status'],'published')
        for k in ['event','sha256','youtube_title','trend_source']:
            row=dict(self.row,slot='yt-20300102-0100',event='foo',sha256='b',youtube_title='Bar',trend_source='other')
            row[k]=self.row[k]
            with self.assertRaises(h.Stop):h.unique(row)
    def test_uncertain(self):
        with patch.object(h,'build',return_value=(self.row,self.post,b'abc')),patch.object(h,'upload',side_effect=TimeoutError('dummy')) as upload:
            self.assertEqual(h.process(self.key,True)['status'],'uncertain')
            with self.assertRaises(h.Stop):h.process(self.key,True)
            upload.assert_called_once()
    def test_facebook_separate(self):
        r={'slot':'20300102-1400','provider':'split','sha256':'abc','facebook':{},'youtube':{}}
        with patch.object(h.p,'build',return_value=(r,{},b'abc')),patch.object(h.p,'STATE',self.base),patch.object(h.p,'LOG',self.base/'log'),patch.object(h.p,'timer'),patch.object(h.p,'enabled'):
            self.assertEqual(h.p.facebook_only(r['slot'])['facebook']['status'],'pending_check')
            self.assertEqual(r['youtube']['status'],'not_requested')
            h.api.wire.assert_not_called()
