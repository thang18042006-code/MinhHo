from piper_tts import PiperVoice,SynthesisConfig
from pathlib import Path
import numpy as np,soundfile as sf, json,os,math,wave
from scipy.signal import butter,sosfilt,resample_poly
v=PiperVoice.load("models/vi_VN-vais1000-medium.onnx")
src=json.loads(Path('script.json').read_text())
sr=48000
audio=np.zeros(sr*180)
def snap(t):return round(t*12)/12
clock=0.
info=[]
def srt(t):
    t=round(t*1000)
    return '%02d:%02d:%02d,%03d'%(t//3600000,t//60000%60,t//1000%60,t%1000)
subs=[]
for i,chunk in enumerate(src):
    scene={'s':clock,'captions':[]};info.append(scene)
    clock+=.33 if i==0 else .18
    for j,line in enumerate(chunk):
        stem=Path(f'audio/{i:02d}-{j:02d}.wav')
        if not stem.exists():
            with wave.open(str(stem),'wb') as f:
                v.synthesize_wav(line,f,syn_config=SynthesisConfig(length_scale=1.16 if i not in [6,11] else 1.22,noise_scale=.43,noise_w_scale=.28))
        raw,rate=sf.read(stem)
        y=resample_poly(raw,320,147)
        y=sosfilt(butter(2,75,fs=sr,btype='highpass',output='sos'),y)
        active=np.where(np.abs(y)>.009)[0]
        y=y[max(0,active[0]-1800):active[-1]+4000]
        y[:900]*=np.linspace(0,1,900); y[-2200:]*=np.linspace(1,0,2200)
        y=y*.129/(np.mean(y*y)**.5)
        y=.87*np.tanh(y/.87)
        start=round(clock*sr)
        audio[start:start+len(y)]=y
        end=clock+len(y)/sr
        ss=round(clock-.04,4)
        ee=round(end+.059,4)
        shown=line.replace('Mười một giờ đêm.','11 giờ đêm.').replace('Hai giờ sáng','2 giờ sáng').replace('Việc nhẹ, lương cao.','“Việc nhẹ, lương cao.”').replace('Chỉ cần thắng một ván là đủ tiền trọ.','“Chỉ cần thắng một ván là đủ tiền trọ.”').replace('Dạo này cậu thế nào? Tớ nghe đây.','“Dạo này cậu thế nào? Tớ nghe đây.”').replace('một trăm nghìn','100.000 đồng').replace('ba trăm nghìn đồng','300.000 đồng')
        scene['captions'].append(dict(s=ss,e=ee,text=shown))
        subs.append(f'{len(subs)+1}\n{srt(ss)} --> {srt(ee)}\n{shown}\n')
        clock=end+(.115 if line.endswith(',') else .21)
        print(f'{i} {j} {ss:.2f} {ee-ss:.2f}  {line}')
    clock=snap(clock+(.27 if i in [0,3,6,8,10] else .1))
    if i==11:clock+=1.
    scene['e']=clock
print('duration',clock)
Path('times.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
Path('loi.srt').write_text('\n'.join(subs))
sf.write('audio/voice.wav',audio[:round(clock*sr)],sr)
