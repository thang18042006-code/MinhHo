import unittest, tempfile, os, json, zipfile
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch
import hourly as h
import production as producer
import vault as v
from studio import budget,editor

class BankTests(unittest.TestCase):
    def setUp(self):
        self.t=datetime(2032,2,29,5,0,tzinfo=h.VN)
        self.key='yt-20320229-0600'
        self.root=tempfile.TemporaryDirectory()
        self.addCleanup(self.root.cleanup)
        self.dir=Path(self.root.name)
        for mock in [patch.object(v,'BANK',self.dir),patch.object(budget,'BASE',self.dir/'meter'),
                     patch.object(h,'now',return_value=self.t),patch.object(h,'STATE',self.dir/'state')]:
            mock.start()
            self.addCleanup(mock.stop)
    def sample(self,i,news=False,style=0):
        return dict(kind='news' if news else 'archive',slug='slug-'+str(i),made=self.t.isoformat(),
                    style=v.STYLES[style],dates=[self.t.isoformat()]*2,source='https://a.vn/'+str(i),
                    trend_source='https://b.vn/'+str(i),sha256=str(i),event='event '+str(i))
    def test_morning_rollover(self):
        for j in [0,1,18,40,47]:
            keys=producer.slots(self.t+timedelta(minutes=30*j))
            self.assertEqual((len(set(keys)),keys[0],keys[-1]),(48,'yt-20320229-0500','yt-20320301-0430'))
            self.assertEqual(sum(h.style(k)==v.STYLES[0] for k in keys),24)
        self.assertEqual(producer.slots(self.t+timedelta(days=1))[0],'yt-20320301-0500')
    def test_pick(self):
        old=self.sample(1)
        hot=self.sample(2,True)
        board=self.sample(3,False,1)
        rows=[old,board,hot]
        self.assertEqual(v.pick(rows,self.key),hot)
        self.assertEqual(v.pick(rows,'yt-20320229-0630'),board)
        self.assertEqual(v.pick(rows,'yt-20320302-0500'),hot)
        self.assertEqual(v.pick(rows,'yt-20320302-0600'),old)
        self.assertIsNone(v.pick([old],'yt-20320229-0630'))
        self.assertEqual(v.counts(rows)['hours'],1)
    def test_30_days(self):
        rows=[self.sample(i,False,i%2) for i in range(1440)]
        self.assertEqual(v.counts(rows)['hours'],720)
        self.assertEqual(producer.targets(self.t,rows)[1],[])
        self.assertEqual(v.counts(rows[:-1])['missing']['whiteboard'],1)
    def test_block_reuse(self):
        p=self.sample(2)
        with v.stage(p['slug']) as d:h.api.atomic(d/'post.json',p)
        self.assertEqual(len(v.catalog()),1)
        for key in ['slug','source','sha256','event']:
            self.assertFalse(v.catalog([{key:p[key],'status':'uncertain'}]))
        self.assertFalse(v.catalog([{'source':p['trend_source']}]))
        with self.assertRaises(h.Stop):
            with v.stage(p['slug']):pass
    def test_budget_after_interruption(self):
        with patch.dict(os.environ,PHIM60S_METER='1',PHIM60S_LOCAL_TOKENS=str(budget.DAY)):
            with budget.charge() as settle:settle(dict(prompt_eval_count=300,eval_count=70))
            with self.assertRaises(RuntimeError):
                with budget.charge():raise RuntimeError()
            self.assertEqual(budget.balance(self.t)['spent'],370+budget.REQUEST)
            self.assertEqual(budget.balance(self.t+timedelta(days=1))['spent'],0)
            with patch.dict(os.environ,PHIM60S_LOCAL_TOKENS='1'):
                with self.assertRaises(h.Stop):
                    with budget.charge():pass
    def test_reject_invalid_zip(self):
        z=self.dir/'bad.zip'
        with zipfile.ZipFile(z,'w') as f:f.writestr('../bad','not an approved file')
        with patch.object(h,'get',return_value={'approved':'sha'}):
            with self.assertRaises(h.Stop):v.ingest(z)
    def test_archive_time(self):
        s=dict(title='Về âm nhạc',event='Năm 2019',scenes=[dict(heading='Tháng 7/2019',lines=['Một kỷ lục.'])])
        self.assertTrue(editor.dated(s))
        s['title']='Tin nóng hôm nay'
        self.assertFalse(editor.dated(s))
    def test_empty_or_blocked(self):
        with patch.dict(os.environ,GITHUB_ACTIONS=''),patch.object(h,'check_window'),patch.object(v,'history',return_value=[]),patch.object(h,'process') as send:
            with self.assertRaises(h.Stop):v.send(self.key,[],True)
            send.assert_not_called()
    def test_plan_never_posts(self):
        p=self.sample(1)
        with patch.dict(os.environ,GITHUB_ACTIONS=''),patch.object(h,'check_window'),patch.object(v,'history',return_value=[]),patch.object(v,'catalog',return_value=[p]),patch.object(v,'prepare',return_value='bundle'),patch.object(h,'process',return_value={}) as send:
            self.assertEqual(v.send(self.key,[])['slug'],p['slug'])
            send.assert_called_once_with(self.key,False,'bundle')

    def test_account_sync(self):
        p=self.sample(1)
        p['youtube_title']='Một bản tin'
        with v.stage(p['slug']) as d:h.api.atomic(d/'post.json',p)
        with patch.object(h.p,'history',return_value=[]):
            self.assertEqual(v.sync([{'source':p['trend_source']}])['ready'][v.STYLES[0]],0)
            self.assertEqual(v.sync([])['ready'][v.STYLES[0]],0)
    def test_changed_choice(self):
        with patch.dict(os.environ,GITHUB_ACTIONS=''),patch.object(h,'check_window'),patch.object(v,'history',return_value=[]),patch.object(v,'catalog',return_value=[self.sample(1)]),patch.object(h,'process') as send:
            with self.assertRaises(h.Stop):v.send(self.key,[],True,expected='wrong-item')
            send.assert_not_called()
    def test_read_only_retry(self):
        api=h.api
        failure=h.Stop('youtube.googleapis.com HTTP 503')
        with patch.object(api,'_wire',side_effect=[failure,{}]) as call,patch.object(api.time,'sleep'):
            self.assertEqual(api.wire(api.YT+'channels'),{})
            self.assertEqual(call.call_count,2)
        for method in ('POST','PUT','DELETE'):
            with patch.object(api,'_wire',side_effect=failure) as call:
                with self.assertRaises(h.Stop):api.wire(api.YT+'videos',method=method)
                self.assertEqual(call.call_count,1)
        with patch.object(api,'_wire',side_effect=h.Stop('youtube.googleapis.com HTTP 403 quotaExceeded')) as call:
            with self.assertRaises(h.Stop):api.wire(api.YT+'videos')
            self.assertEqual(call.call_count,1)
    def test_assigned_cloud_clock(self):
        import checkin
        for i in range(48):
            t=self.t+timedelta(minutes=i*30+28)
            self.assertEqual(checkin.resolve(t-timedelta(minutes=5))[1],(t+timedelta(minutes=32)).strftime(h.SLOT))
            with self.assertRaises(h.Stop):checkin.resolve(t-timedelta(minutes=5,seconds=1))
            self.assertEqual(checkin.resolve(t+timedelta(minutes=10))[1],(t+timedelta(minutes=32)).strftime(h.SLOT))
            with self.assertRaises(h.Stop):checkin.resolve(t+timedelta(minutes=21))
    def test_spare_after_first_two(self):
        now=self.t
        # 05h00 prepares 06h00, then 06h30. Covering only the same style is insufficient.
        a,b=self.sample(10,True,0),self.sample(11,True,1)
        self.assertTrue(producer.targets(now,[a,a])[2])
        self.assertFalse(producer.targets(now,[a,b])[2])
