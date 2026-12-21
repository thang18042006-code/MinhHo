from pathlib import Path as P
from PIL import Image
import numpy as np, json, subprocess as sp
q=json.loads(P('review/final.json').read_text());a,b=q['streams']
assert a['codec_name']=='h264' and a['width']==1080 and a['height']==1920 and a['r_frame_rate']=='24/1' and int(a['nb_frames'])==1440
assert b['sample_rate']=='48000' and b['channels']==2
assert all(float(i['duration'])==60 for i in [a,b,q['format']])
t=json.loads(P('film/timings.json').read_text());srt=P('voice.srt').read_text().strip().split('\n\n')
assert len(t)==len(srt)==20
cues=[round(12*(s['s']+s['e'])) for s in t];thumb=Image.new('RGB',(900,20*65));textpx=[]
for j,(n,x) in enumerate(zip(cues,t)):
 assert x['t'] in srt[j] and x['s']<x['e']<=60 and (j==0 or t[j-1]['e']<=x['s'])
 im=Image.open('frames/f%05d.jpg'%n).crop((0,1390,1080,1585));textpx.append(int((np.array(im.convert('L'))>190).sum()));thumb.paste(im.resize((360,65)),((j%2)*360,(j//2)*65))
thumb.crop((0,0,720,650)).save('review/caption-sheet.jpg',quality=88)
assert min(textpx)>900
w=sp.check_output(['ffmpeg','-v','error','-i','CR7-1000.mp4','-vn','-f','f32le','-ac','1','-ar','16000','-'])
y=np.frombuffer(w,dtype='<f');assert len(y)>=959950
z=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','mix.wav','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f')
cc=[float(np.corrcoef(y[s:e],z[s:e])[0,1]) for s,e in ((round(w['s']*16000),round(w['e']*16000)) for w in t)]
assert min(cc)>.97
data=sp.check_output(['ffmpeg','-v','error','-i','CR7-1000.mp4','-vf','scale=54:96,format=gray','-an','-f','rawvideo','-'])
r=np.frombuffer(data,dtype=np.uint8).reshape((-1,96,54))
assert len(r)==1440 and min(r.std(axis=(1,2)))>14
print('verified frames',len(r),'subtitles',len(t),'min correlation',min(cc),'lowest image contrast',min(r.std(axis=(1,2))))
P('review/checks.json').write_text(json.dumps(dict(caption_pixels=textpx,mix_sync=cc,frames=len(r))))
