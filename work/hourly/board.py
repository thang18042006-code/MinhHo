"""Render original vector boards through Cuongyd196/whiteboard-video in portrait mode."""
import sys,json,hashlib,re,io,subprocess,math
from pathlib import Path
from xml.etree import ElementTree
import cairosvg
from PIL import Image,ImageFont
WB=Path('/workspace/.agents/skills/whiteboard-video')
D=Path.cwd()
B=D/'boards'; B.mkdir(exist_ok=True)
fps=24
W,H=720,1280
def need(b,msg):
    if not b:raise ValueError(msg)
def read(p):return json.loads(Path(p).read_text())
def cmd(args,**kw):return subprocess.run([str(a) for a in args],check=True,**kw)
def layer(art):
    need(not re.search(r'(?i)(?:href|url\s*\(|<!|<\?|script|image|onload|foreignobject|style=|<text)',art),'Chỉ dùng nét vector cục bộ.')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 720 1280"><g fill="none" stroke="#303039" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">{art}</g></svg>'
    tags={'svg','path','g','rect','line','polyline','polygon','circle','ellipse'}
    need(all(x.tag.split('}')[-1] in tags for x in ElementTree.fromstring(svg).iter()),'Kiểm tra thẻ SVG.')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('RGBA')
def clock(t):
    n=round(t*100)
    return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'
def lines(text,size,limit):
    font=ImageFont.truetype('assets/BeExtraBold.ttf',size)
    clean=re.sub(r'[{}\\]','',text).strip()
    words=clean.split()
    if font.getlength(clean)<limit:return clean
    possible=[(' '.join(words[:i]),' '.join(words[i:])) for i in range(1,len(words))]
    need(bool(possible),'Rút ngắn chữ trên bảng.')
    pair=min(possible,key=lambda a:max(map(font.getlength,a)))
    need(max(map(font.getlength,pair))<=limit+6,'Cần rút ngắn '+clean)
    return r'\N'.join(pair)
def ass(caps,boards,starts):
    doc="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Be Vietnam Pro ExtraBold,78,&H00443829,&H00000000,&H00D7EBF5,&H00D7EBF5,-1,0,0,0,100,100,0,0,1,1,0,5,0,0,0,1
Style: Voice,Be Vietnam Pro ExtraBold,50,&H00D7EBF5,&H00000000,&H00382B24,&H00382B24,-1,0,0,0,100,100,0,0,3,10,0,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    for i,b in enumerate(boards):
        title=lines(b['heading'],78,875)
        doc+=f'Dialogue: 0,{clock(starts[i]/24)},{clock(starts[i+1]/24)},Title,,0,0,0,,{{\\pos(513,242)\\fad(90,70)}}{title}\n'
    for c in caps:
        line=lines(c['text'],50,875)
        doc+=f"Dialogue: 1,{clock(c['s'])},{clock(c['e'])},Voice,,0,0,0,,{{\\pos(513,1475)}}{line}\n"
    (B/'text.ass').write_text(doc)
def prepare():
    caps=[c for o in read('times.json') for c in o['captions']]
    boards=read('boards.json')
    cues=[p['cue'] for b in boards for p in b['parts']]
    need(cues and cues[0]==1 and cues==sorted(set(cues)) and cues[-1]<=len(caps),'Số thứ tự mốc lời phải tăng dần từ 1.')
    starts=[0]+[round(24*(caps[b['parts'][0]['cue']-1]['s']-.075)) for b in boards[1:]]+[1440]
    ass(caps,boards,starts)
    manifests=[]
    for i,b in enumerate(boards):
        name='scene-%02d'%(i+1)
        frames=starts[i+1]-starts[i]
        duration=round(frames*1000/24)
        parts=b['parts']
        bounds=[max(60,round(1000*(caps[r['cue']-1]['s']-starts[i]/24))) for r in parts]+[duration-500]
        pic=Image.new('RGBA',(W,H),'#F5EBD7')
        elements=[];boxes=[]
        for j,r in enumerate(parts):
            im=layer(r['art'])
            bb=im.getbbox()
            need(bb is not None,'Thiếu nét '+name)
            x,y,u,v=bb
            need(8<x<u<W-8 and 218<y<v<909,'Rời vùng vẽ '+name+' '+str(bb))
            for a,b0,c,d in boxes:need(x>=c+3 or u+3<=a or y>=d+3 or v+3<=b0,'Tách đối tượng chồng trong '+name)
            boxes.append(bb)
            pic.alpha_composite(im)
            start=bounds[j]
            span=bounds[j+1]-start-90
            need(span>=390,'Vùng quá ngắn '+name)
            elements.append(dict(id='art-'+str(j+1),label=r['label'],narrativeRole=r['label'],sequence=j+1,type='object',
                subtitle=caps[r['cue']-1]['text'],region=dict(x=x-1,y=y-1,width=u-x+2,height=v-y+2),
                reveal=dict(direction='top_to_bottom',startMs=start,durationMs=span,maskPaddingPx=0,protectedRegions=[]),
                handPath=dict(start=[x,y],end=[u,v],easing='easeInOut')))
        pic.convert('RGB').save(B/(name+'.png'))
        meta=dict(sceneId=name,canvas=dict(width=W,height=H),sceneDurationMs=duration,storyBasis=b['heading'],elements=elements)
        (B/(name+'.annotation.json')).write_text(json.dumps(meta,indent=2,ensure_ascii=False))
        manifests.append(dict(name=name,frames=frames))
    (B/'timing.json').write_text(json.dumps(manifests))
    print('Số bảng',len(manifests),'• số khung',sum(m['frames'] for m in manifests))
def render():
    manifests=read(B/'timing.json')
    listing=[]
    for m in manifests:
        name=m['name'];out=B/(name+'.mp4')
        with (B/(name+'.log')).open('w') as log:
            cmd([sys.executable,WB/'scripts/render_stream_whiteboard.py',B/(name+'.png'),B/(name+'.annotation.json'),out,
                WB/'assets/drawing-hand.png','--fps','24','--cap-long-edge','1280','--grid-edge','10','--ink-path','grid','--color-fill','contour-wipe','--pause','off'],cwd=WB,stdout=log,stderr=subprocess.STDOUT)
        need(out.exists(),'Lỗi kết xuất '+name)
        listing.extend(["file '"+name+".mp4'",'duration %.8f'%(m['frames']/fps)])
        print(name,'đã dựng',flush=True)
    (B/'concat.txt').write_text('\n'.join(listing)+'\n')
    mp4=D/'tmp/news.mp4'
    cmd(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','1','-i',B/'concat.txt','-i','audio/mix.wav',
        '-map','0:v','-map','1:a','-vf','fps=24,tpad=stop_mode=clone:stop_duration=1,trim=end_frame=1440,scale=1080:1920:flags=lanczos,setsar=1,ass=boards/text.ass:fontsdir=assets,format=yuv420p',
        '-c:v','libx264','-preset','veryfast','-threads','4','-crf','19','-g','48','-c:a','aac','-b:a','160k','-ar','48000','-ac','2',
        '-af','volume=1dB,alimiter=limit=0.87:level=0:latency=1','-t','60','-movflags','+faststart',mp4])
    (B/'render.json').write_text(json.dumps(dict(style='whiteboard',sha256=hashlib.sha256(mp4.read_bytes()).hexdigest())))
if __name__=='__main__':
    if sys.argv[1]=='prepare':prepare()
    elif sys.argv[1]=='render':render()
    else:raise SystemExit('Dùng prepare hoặc render')
