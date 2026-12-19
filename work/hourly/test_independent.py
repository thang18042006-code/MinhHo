import os, tempfile, unittest
from pathlib import Path
from datetime import datetime, timedelta
from unittest.mock import patch
import independent as w
from studio import editor as e, objects
from hourly import VN, Stop, hour, style

class Studio(unittest.TestCase):
    def setUp(self):
        self.t=datetime(2032,2,29,23,20,tzinfo=VN)
        self.sha='b'*40
        self.key='yt-20320301-0000'
        self.ci=dict(head_sha=self.sha,head_branch='main',event='schedule',path='.github/workflows/studio-check.yml',
            repository={'full_name':w.REPO},display_title='RSS 12 * * * *',status='completed',conclusion='success',
            run_attempt=1,created_at=(self.t-timedelta(minutes=8)).isoformat())
    def test_daily(self):
        keys=set()
        for index in range(48):
            now=self.t+timedelta(minutes=index*30)
            k=w.slot(now)
            keys.add(k)
            self.assertEqual(hour(k),now+timedelta(minutes=40))
            self.assertEqual(style(k),'whiteboard' if index%2 else 'vox_lowpoly')
            self.assertIsNone(w.slot(now-timedelta(seconds=1)))
            self.assertEqual(w.slot(now+timedelta(minutes=9,seconds=59)),k)
            self.assertIsNone(w.slot(now+timedelta(minutes=10)))
        self.assertEqual(len(keys),48)
    def test_gate(self):
        def allow(**params):return w.eligible(dict(self.ci,**params),self.key,self.sha,self.t)
        self.assertTrue(allow())
        for params in [dict(head_sha='a'*40),dict(run_attempt=2),dict(conclusion='failure'),dict(event='workflow_dispatch'),
                       dict(display_title='RSS 42 * * * *'),dict(created_at=(self.t-timedelta(hours=1)).isoformat()),
                       dict(head_branch='other'),dict(repository={'full_name':'other/fork'}),dict(status='in_progress'),
                       dict(path='other.yml'),dict(created_at=(self.t+timedelta(minutes=1)).isoformat())]:
            self.assertFalse(allow(**params))
    def test_github_cannot_publish(self):
        with patch.dict(os.environ,GITHUB_ACTIONS='true'),patch.object(w.h,'process') as process:
            with self.assertRaises(Stop):w.produce(self.key,1)
            process.assert_not_called()
    def test_source_allowlist(self):
        self.assertTrue(e.origin('https://tuoitre.vn/a'))
        for link in ['file:///tmp/foo','http://tuoitre.vn/a','https://tuoitre.vn@localhost/a','https://tuoitre.vn.evil.example/a','https://127.0.0.1/a','https://znews.vn/a?redirect=x']:
            self.assertFalse(e.origin(link))
        self.assertFalse(e.recent((self.t+timedelta(minutes=1)).isoformat(),self.t))
        self.assertFalse(e.recent((self.t-timedelta(hours=48,seconds=1)).isoformat(),self.t))
    def test_report(self):
        body='Nghệ sĩ giới thiệu chương trình biểu diễn trước nhiều khán giả. '
        page='<meta property="article:published_time" content="'+self.t.isoformat()+'"><div itemprop="articleBody">' + ''.join(f'<p>{body}{i}</p>' for i in range(10))+'</div><p>Quảng cáo</p>'
        row={'url':'https://thanhnien.vn/a','host':'thanhnien.vn','date':self.t.isoformat()}
        with patch.object(e,'fetch',return_value=page.encode()):
            self.assertNotIn('Quảng cáo',e.article(row,self.t)['body'])
            self.assertIsNone(e.article(row,self.t+timedelta(days=3)))
    def test_graphics(self):
        icons=list(objects.SHAPES)
        shots=[dict(icon=icons[i%len(icons)],heading='Bản tin') for i in range(11)]
        result=objects.boards(shots)
        self.assertEqual(len(result),6)
        self.assertEqual([part['cue'] for row in result for part in row['parts']],[1,2,4,6,8,10,12,14,16,18,20,21])
        with self.assertRaises(KeyError):objects.boards([dict(icon='<script>',heading='x')]*11)
    def test_content(self):
        self.assertFalse(e.clean('Tin đồn mới nhất',40))
        self.assertFalse(e.clean('<script>foo</script>',100))
        self.assertTrue(e.similar('Nhạc sĩ biểu diễn bài mới','Nhạc sĩ biểu diễn bài mới!'))
        self.assertFalse(e.similar('Nhạc sĩ biểu diễn bài mới','Giá vé ngày hội bóng đá'))
    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as temp,patch.object(w,'ROOT',Path(temp)),patch.object(w.h.p,'STATE',Path(temp)),patch.object(w.h,'process') as process:
            with patch('sys.argv',['independent.py','preview']):
                with self.assertRaises(Stop):w.main()
            process.assert_not_called()
    def test_unverified_script(self):
        pair=[dict(host=d,url='https://'+d+'/a',date=self.t.isoformat(),body='Nhạc sĩ A công bố sẽ ra mắt album tại Hà Nội.') for d in ('tuoitre.vn','thanhnien.vn')]
        draft=dict(title='Nhạc sĩ A có gì mới?',person='Nhạc sĩ A',event='Ra mắt album',evidence=['Chi tiết bịa ra không được đăng ở bất cứ báo nào.']*2)
        with self.assertRaisesRegex(Stop,'trích dẫn'):e.validate(draft,pair,[],self.t)
        pair[1]=pair[0]
        with self.assertRaisesRegex(Stop,'Nguồn'):e.validate(draft,pair,[],self.t)
