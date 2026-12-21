from pathlib import Path as P
import json,wave,hashlib,numpy as np,soundfile as sf,subprocess as sp
from scipy.signal import butter,sosfilt,resample_poly
from piper_tts import PiperVoice,SynthesisConfig
sr=48000
b=5/3
model=P('../tech/models/vi_VN-vais1000-medium.onnx')
voice=PiperVoice.load(str(model))
# Bar start, end, onscreen and Vietnamese phonetic override.
lines=[
(.09,1.88,'Ronaldo còn thiếu 9 hay 10 bàn?','Rô nan đô còn thiếu chín hay mười bàn?'),
(2.01,3.86,'Để chạm mốc 1.000, sao lại có hai đáp án?','Để chạm mốc một nghìn, sao lại có hai đáp án?'),
(4.06,5.83,'Tua lại năm 2002, trong màu áo Sporting.','Tua lại năm hai nghìn lẻ hai, trong màu áo Sờ po tinh.'),
(6,6.96,'Phút 34, chân phải.','Phút ba mươi tư, chân phải.'),
(7,7.96,'Bù giờ, đánh đầu.','Bù giờ, đánh đầu.'),
(8.06,9.87,'Chỉ trong một trận, anh có ngay hai bàn đầu tiên!','Chỉ trong một trận, anh có ngay hai bàn đầu tiên!'),
(10,11.92,'Bàn thứ 100, anh sút tung lưới Tottenham.','Bàn thứ một trăm, anh sút tung lưới Tốt ten ham.'),
(12.03,13.94,'Đến bàn thứ 500, anh đã khoác áo Real Madrid.','Đến bàn thứ năm trăm, anh đã khoác áo Rê an Ma đờ rít.'),
(14.06,15.9,'Bàn thứ 600 đến ở chung kết Champions League.','Bàn thứ sáu trăm đến ở chung kết Cham pi ần lích.'),
(16.02,17.92,'Trở lại MU, anh ghi bàn thứ 800 vào lưới Arsenal.','Trở lại em u, anh ghi bàn thứ tám trăm vào lưới Ác sê nan.'),
(18.03,19.69,'Còn nhớ phút anh ghi bàn đầu tiên không?','Còn nhớ phút anh ghi bàn đầu tiên không?'),
(19.78,21.92,'Gần 22 năm sau, bàn thứ 900 cũng đến ở phút 34!','Gần hai mươi hai năm sau, bàn thứ chín trăm cũng đến ở phút ba mươi tư!'),
(22.05,23.91,'24 năm sau cú đúp đầu tiên, lại một cú đúp.','Hai mươi tư năm sau cú đúp đầu tiên, lại một cú đúp.'),
(24.02,25.94,'Giải Saudi tính cú đánh đầu là bàn 990.','Giải Sao đi tính cú đánh đầu là bàn chín trăm chín mươi.'),
(26.03,27.78,'Chân trái nâng tổng số lên 991.','Chân trái nâng tổng số lên chín trăm chín mươi mốt.'),
(28.01,29.79,'Nhưng theo Znews, Opta tính ít hơn một bàn.','Nhưng theo dét niu, Óp ta tính ít hơn một bàn.'),
(29.94,31.05,'Trong trận gặp Al Faisaly,','Trong trận gặp An Phai sa ly,'),
(31.1,32.88,'Ronaldo có chạm bóng trước khi bóng đổi hướng?','Rô nan đô có chạm bóng trước khi bóng đổi hướng?'),
(33.00,34.53,'Còn Ronaldo nói, cứ từng bước một.','Còn Rô nan đô nói, cứ từng bước một.'),
(34.6,35.94,'Bạn muốn anh ghi bàn thứ 1.000 thế nào?','Bạn muốn anh ghi bàn thứ một nghìn thế nào?'),
]
def stamp(t):
 t=round(t*1000)
 return '%02d:%02d:%02d,%03d'%(t//3600000,t//60000%60,t//1000%60,t%1000)
out=np.zeros(60*sr);tim=[];srt=[]
for j,(st,ed,sub,line) in enumerate(lines):
 speed=1.095
 path=P('clips')/(hashlib.sha1((line+str(speed)).encode()).hexdigest()[:12]+'.wav')
 if not path.exists():
  with wave.open(str(path),'wb') as f:voice.synthesize_wav(line,f,syn_config=SynthesisConfig(length_scale=speed,noise_scale=.4,noise_w_scale=.32))
 x,rate=sf.read(path)
 x=resample_poly(x,320,147)
 x=sosfilt(butter(2,88,fs=sr,btype='highpass',output='sos'),x)
 active=np.where(abs(x)>.009)[0];x=x[max(0,active[0]-940):active[-1]+2400]
 scale=(len(x)/sr)/((ed-st)*b-.031)
 print('%2d %5.2f - %5.2f %4.2f %4.2f '%(j,st*b,ed*b,len(x)/sr,scale),sub)
 if scale>1.0 or scale<.94:
  tempo=max(.93,scale*1.008)
  x=np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','atempo='+str(tempo),'-f','f32le','-'],input=x.astype('<f').tobytes(),capture_output=True,check=True).stdout,'<f').astype(float)
 x[:600]*=np.linspace(0,1,600);x[-1480:]*=np.linspace(1,0,1480)
 x+=.25*sosfilt(butter(2,(1600,6000),fs=sr,btype='bandpass',output='sos'),x)
 x*=.14/np.std(x)
 x=.82*np.tanh(x/.82)
 start=st*b;pos=round(start*sr);end=start+len(x)/sr
 assert end<=ed*b+.025,(j,end,ed*b)
 out[pos:pos+len(x)]+=x
 ta=max(0,start-.04);tb=min(ed*b+.025,end+.09)
 if j: assert tim[-1]['e']<ta
 tim.append({'s':round(ta,4),'e':round(tb,4),'t':sub})
 srt.append(str(j+1)+'\n'+stamp(ta)+' --> '+stamp(tb)+'\n'+sub+'\n')
P('voice.srt').write_text('\n'.join(srt))
P('film/timings.json').write_text(json.dumps(tim,ensure_ascii=False))
P('times.json').write_text('[{"s":0,"e":60}]')
sf.write('voice.wav',out,sr,subtype='PCM_24')
