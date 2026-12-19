"""Bind local animation assets to a validated script, with no generated code."""
import json, re, subprocess, os, statistics
from pathlib import Path
from .objects import boards
from platform_api import require, Stop, atomic
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
VOICE=ROOT/'animation-skills/kit/.venv/bin/python'
INK=ROOT/'.agents/skills/whiteboard-video/.venv/bin/python'
TEMPLATE=ROOT/'work/yt-special-20261219'

def setup(d,story,style):
    scenes=story['scenes']
    atomic(d/'script.json',[x['lines'] for x in scenes])
    if style=='whiteboard':
        atomic(d/'boards.json',boards(scenes))
    else:
        lib=(TEMPLATE/'low.js').read_text().split('function hamlet(){')[0]
        (d/'low.js').write_text(lib+(HERE/'gallery.js').read_text())
        tail=(TEMPLATE/'film.js').read_text().split('let prevIndex=-1;')[1].split('window.go=draw;')[0]
        (d/'film.js').write_text((HERE/'story.js').read_text()+'\nlet prevIndex=-1;'+tail+'window.go=draw;\n')
    # Fit narration to the minute with a measured second pass, never truncate speech.
    speak=d/'speak.py'
    code=speak.read_text().replace('speed=1.13',"speed=float(os.environ.get('PIPER_LENGTH','1.13'))")
    code=code.replace("print('Spoken',total", """Path('tmp/duration').write_text(str(total))
if not 45.5<=total<=54:raise SystemExit(42)
print('Spoken',total""")
    speak.write_text(code)
    mix=d/'mix.py'
    seed=sum(map(ord,story['title']))
    code=mix.read_text().replace('default_rng(149)',f'default_rng({seed})')
    code=code.replace('freq=f(n)',f'freq=f(n+({seed%7-3}))').replace('w=x*f(n)',f'w=x*f(n+({seed%7-3}))')
    code=code.replace('w=x*2*np.pi*f(n)',f'w=x*2*np.pi*f(n+({seed%7-3}))')
    mix.write_text(code)

def quality(d,story):
    times=json.loads((d/'times.json').read_text())
    require([[v['text'] for v in t['captions']] for t in times]==[x['lines'] for x in story['scenes']],'Lời thoại đã đổi.')
    captions=[v for t in times for v in t['captions']]
    require(all(.6<=v['e']-v['s']<=6.2 and len(v['text'])<=31*(v['e']-v['s']) for v in captions),'Tốc độ phụ đề không phù hợp.')
    require(times[0]['e']<=4.3 and captions[-1]['e']>56,'Kiểm tra câu mở hoặc kết.')
    report=(d/'tmp/quality.log').read_text().split('Summary:')[-1]
    level=float(re.search(r'I:\s+(-?[\d.]+) LUFS',report).group(1))
    peak=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',report).group(1))
    require(-24<=level<=-11 and peak<=0,'Âm lượng ngoài ngưỡng.')
    filename=d/'tmp/news.mp4'
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',filename]))['streams'][0]
    require(info['r_frame_rate']=='24/1' and info['nb_frames']=='1440','Thiếu khung hình.')
    raw=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',filename,'-vf','fps=2,scale=54:96,format=gray','-f','rawvideo','-'])
    size=54*96
    frames=[raw[i:i+size] for i in range(0,len(raw),size)]
    # The whiteboard clears for one sample as the hand starts a new page.
    low={i for i,f in enumerate(frames[:-1]) if statistics.pstdev(f)<=10}
    transitions=[0.]+[times[n]['captions'][0]['s']-.075 for n in (2,4,6,8,10)]
    valid_blank=(d/'boards/render.json').is_file() and all(
        min(abs(i/2+.25-t) for t in transitions)<.52 and i+1 not in low for i in low)
    require(len(frames)==120 and (not low or valid_blank),'Khung hình trống.')
    for j in range(0,114,6):
        require(any(sum(abs(a-b) for a,b in zip(frames[k],frames[k+1]))>size*.31 for k in range(j,j+5)),'Cảnh đứng quá lâu.')
    return {'lufs':level,'peak':peak,'captions':len(captions),'frames':1440,'samples':len(frames)}

def render(d,story,style):
    setup(d,story,style)
    with (d/'tmp/render.log').open('w') as log:
        def run(*args):
            subprocess.run(args,cwd=d,stdout=log,stderr=subprocess.STDOUT,check=True)
        speed=1.13
        for _ in range(3):
            p=subprocess.run([VOICE,'speak.py'],env=dict(os.environ,PIPER_LENGTH=str(speed)),cwd=d,stdout=log,stderr=subprocess.STDOUT)
            if p.returncode!=42:
                p.check_returncode()
                break
            total=float((d/'tmp/duration').read_text())
            speed=round(max(.82,min(1.48,speed*49/total)),3)
        else:raise Stop('Bản đọc không khớp thời lượng.')
        run(VOICE,'mix.py')
        if style=='whiteboard':
            for mode in ('prepare','render'):
                run(INK,HERE.parent/'board.py',mode)
        else:
            run(VOICE,'prep.py')
            atomic(d/'film/story.json',{'person':story['person'],'scenes':story['scenes']})
            run('bash','produce.sh')
        run('bash','qc.sh')
    return quality(d,story)
