import json,wave,os,hashlib,math
import numpy as np, soundfile as sf
from piper_tts import PiperVoice,SynthesisConfig
from pathlib import Path
from scipy.signal import butter,sosfilt,resample_poly
voice=PiperVoice.load('models/vi_VN-vais1000-medium.onnx')
script=json.loads(Path('script.json').read_text())
sr=48000
clips=[]
aud=np.zeros(sr*60)
def srt(t):
 t=round(t*1000)
 return '%02d:%02d:%02d,%03d'%(t//3600000,t//60000%60,t//1000%60,t%1000)
for i,row in enumerate(script):
 li=[];clips.append(li)
 for j,txt in enumerate(row):
  spoken=txt.replace('Orion','Ô ri ôn').replace('NASA','Na sa').replace(' HD',' hát đê').replace('laser','la de')
  txt=txt.replace('một trăm','100').replace('Tháng tư năm hai nghìn không trăm hai mươi sáu','Tháng 4 năm 2026').replace('bốn trăm năm mươi ghi ga bai','450 GB').replace('hai trăm sáu mươi mê ga bít mỗi giây','260 megabit mỗi giây')
  speed=1.11
  name=Path('audio/'+hashlib.sha1((spoken+str(speed)).encode()).hexdigest()[:9]+'.wav')
  if not name.exists():
   with wave.open(str(name),'wb') as f:
    voice.synthesize_wav(spoken,f,syn_config=SynthesisConfig(length_scale=speed,noise_scale=.44,noise_w_scale=.31))
  a,rate=sf.read(name)
  a=resample_poly(a,320,147)
  a=sosfilt(butter(2,78,fs=sr,btype='highpass',output='sos'),a)
  active=np.where(abs(a)>.008)[0];a=a[max(0,active[0]-1580):active[-1]+3820]
  a[:900]*=np.linspace(0,1,900);a[-1900:]*=np.linspace(1,0,1900)
  a=a*.136/np.std(a)
  a=.89*np.tanh(a/.89)
  li.append((a,txt))
total=sum(len(a)/sr for row in clips for a,_ in row)
print('Spoken',total,'remainder',60-total)
groups=[];subs=[];start=0.
gaps=[.32,.21,.17,.48,.27,.19,.20,.32,.42,.45,.24]
ends=[.43,.31,.25,.56,.38,.29,.32,.32,.40,.52,1.25]
space=sum(ends)+sum(gaps[i]*(len(c)-1) for i,c in enumerate(clips))
k=(60-total-.34)/space
print('gap scale',k)
for i,row in enumerate(clips):
 s={'s':start,'captions':[]}
 groups.append(s)
 cursor=start+(.34 if i==0 else min(.135,.125*k))
 for j,(a,txt) in enumerate(row):
  pos=round(cursor*sr);aud[pos:pos+len(a)]=a
  end=cursor+len(a)/sr
  t0=round(cursor-.052,4);t1=round(end+min(.065,.058*k),4)
  cap={'s':t0,'e':t1,'text':txt};s['captions'].append(cap)
  subs.append(str(len(subs)+1)+'\n'+srt(t0)+' --> '+srt(t1)+'\n'+txt+'\n')
  print(i,j,round(t0,2),round(t1,2),txt)
  cursor=end+gaps[i]*k
 start=end+ends[i]*k-min(.135,.125*k)
 s['e']=start if i+1<len(clips) else 60.
Path('times.json').write_text(json.dumps(groups,ensure_ascii=False,indent=2))
Path('loi.srt').write_text('\n'.join(subs))
sf.write('audio/voice.wav',aud,sr,subtype='PCM_24')
