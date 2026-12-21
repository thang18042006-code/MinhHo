"""Validate a snapshot or a restored workspace using offline checks only."""
from datetime import datetime,timedelta
import sys,subprocess,ast,hashlib,json,os
from pathlib import Path
r=Path(__file__).resolve().parents[1]
os.chdir(r)
os.environ['PYTHONDONTWRITEBYTECODE']='1'
sys.dont_write_bytecode=True
def read(path):return json.loads(Path(path).read_text())
def run(*args,cwd='.'):subprocess.run(args,cwd=cwd,check=True)
if (r/'MANIFEST.sha256').exists():
    for line in (r/'MANIFEST.sha256').read_text().splitlines():
        expected,rel=line.split('  ',1)
        assert hashlib.sha256((r/rel).read_bytes()).hexdigest()==expected,rel
for folder in ('work/daily','work/hourly','work/cr7-moc-1000','.agents/skills/whiteboard-video/scripts','animation-skills/codex/skills'):
    for path in Path(folder).rglob('*.py'):
        if '.venv' not in path.parts and 'node_modules' not in path.parts:
            ast.parse(path.read_text(),filename=str(path))
channels=read('config/channels.json')
fb=read('config/automations/facebook.json')
yt=read('config/automations/youtube.json')
assert not fb['auto_enable_on_restore'] and not yt['auto_enable_on_restore']
assert 'FREQ=HOURLY;BYMINUTE=28,58' in yt['schedule'] and 'BYHOUR=5,8,12,15,18,20' in fb['schedule']
assert fb['timezone']==yt['timezone']==channels['timezone']=='Asia/Ho_Chi_Minh'
assert 'BYHOUR=5;' in read('config/automations/morning.json')['schedule']
assert 'fb-stage' in fb['prompt'] and 'whiteboard' in yt['prompt']
assert hashlib.sha256(Path('work/daily/direct/facebook.js').read_bytes()).hexdigest() in fb['prompt']
assert len(list(Path('animation-skills/codex/skills').glob('*/SKILL.md')))==15
assert Path('.agents/skills/whiteboard-video/assets/drawing-hand.png').is_file()
sys.path.insert(0,str(r/'work/hourly'))
import hourly as h
assert h.api.CHANNEL_ID==channels['youtube']['channel_id'] and h.api.PAGE==channels['facebook']['page_id']
assert h.p.PROFILE==channels['facebook']['profile']
assert {f'{k:02}:00':v[:2]+':'+v[2:] for k,v in h.p.SLOTS.items()}==channels['facebook']['prepare_to_publish']
scheduled=datetime(2032,2,29,0,20,tzinfo=h.VN)
keys=set()
for i in range(48):
    at=scheduled+timedelta(minutes=i*30)
    key=h.nextkey(at)
    assert h.hour(key)==at+timedelta(minutes=40)
    assert h.style(key)==channels['youtube']['slot_minutes'][key[-2:]]
    keys.add(key)
assert len(keys)==48
run(sys.executable,'-m','unittest','-q','test_hourly','test_independent','test_vault',cwd='work/hourly')
run(sys.executable,'-m','unittest','-q','test_direct',cwd='work/daily/direct')
for path in ['scripts/windows/run.sh','scripts/windows/install.sh','scripts/install.sh','work/daily/start.sh','work/daily/env.sh']:run('bash','-n',path)
run('node','--check','work/daily/direct/facebook.js')
run(sys.executable, '-B', 'scripts/check_api.py')
for path in Path('work/cr7-moc-1000').glob('*.sh'):
    run('bash', '-n', str(path))
run('node', '--check', 'work/cr7-moc-1000/render.cjs')
print('OK • 15 kỹ năng + whiteboard • 48 khung YouTube • 6 khung Facebook • chỉ kiểm tra nội bộ')
