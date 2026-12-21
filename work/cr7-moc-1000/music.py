import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,fftconvolve
from pathlib import Path
sr=48000;dur=60;L=sr*60;bt=60/144;bar=4*bt
R=np.random.default_rng(7991);PI=np.pi;T=PI*2
def zeros():return np.zeros((L,2),np.float32)
drums=zeros();sub=zeros();melo=zeros();fx=zeros();pad=zeros();crowd=zeros()
def tt(d):return np.arange(round(d*sr))/sr
def hz(m):return 440*2**((m-69)/12)
def filt(x,f,k='lowpass',o=2):return sosfilt(butter(o,f,k,fs=sr,output='sos'),x,axis=0)
def noise(x,lo,hi):return filt(R.normal(0,1,len(x)),(lo,hi),'bandpass')
def fade(x,a,b):return np.minimum(x/max(a,.00001),1)*np.minimum((x[-1]+1/sr-x)/max(b,.00001),1)
def add(track,t,y,vol=1,p=0):
 j=round(t*sr);l=max(0,-j);h=min(len(y),len(track)-j)
 if h<=l:return
 for ch,s in [(0,-1),(1,1)]:track[j+l:j+h,ch]+=y[l:h]*vol*np.sqrt(1+s*p)
def kick(t,v=1):
 x=tt(.38);phase=T*(47*x+1.97*(1-np.exp(-x*81))+.93*(1-np.exp(-x*360))+.45*(1-np.exp(-x*16)))
 y=np.sin(phase)*np.exp(-x*9.8)+.26*noise(x,730,4800)*np.exp(-155*x)
 y=np.tanh(y*1.66)*fade(x,.0006,.053)
 add(drums,t,y,.72*v)
def clap(t,v=1):
 x=tt(.23);n=noise(x,1300,9200);e=0
 for ofs in (0,.009,.019,.029):e=e+np.where(x>ofs,np.exp(-(x-ofs)*(22 if ofs==.029 else 250)),0)
 y=n*e*.65+.48*noise(x,630,1900)*np.exp(-x*24)+.24*np.sin(T*(173*x+.41*(1-np.exp(-x*115))))*np.exp(-x*39)
 add(drums,t,y*fade(x,.0007,.04),v*.37,.12)
def hat(t,v=.6,op=False,p=0):
 x=tt(.21 if op else .073);y=noise(x,6900,16500)*.73+.24*np.sin(T*9643*x)*np.sin(T*7185*x)
 y*=np.exp(-x*(18 if op else 73))*fade(x,.0007,.025)
 add(drums,t,y,.145*v,p)
def rim(t,v=.6,p=0):
 x=tt(.109);ph=T*(270*x+.29*(1-np.exp(-x*180)))
 y=(np.sin(ph)+.65*np.sin(ph*2.34)+.52*noise(x,1400,4200))*np.exp(-45*x)
 add(drums,t,y*fade(x,.0002,.023),v*.183,p)
def bass(t,n,beats,vol=1,slide=0):
 x=tt(beats*bt);f=hz(n)*2**(np.clip((x-x[-1]+.127)/.119,0,1)*slide/12)
 ph=T*(np.cumsum(f)/sr+.155*(1-np.exp(-x*43)))
 y=np.tanh(1.39*(np.sin(ph)+.26*np.sin(2*ph)+.105*np.sin(3*ph+.24)))*np.exp(-x*.94)
 y=filt(y,440);y*=fade(x,.014,.039)*(1-.92*np.exp(-17*x))
 add(sub,t,y,.57*vol)
def cow(t,n,v,p=0,dt=.75):
 x=tt(dt);f=hz(n);phase=T*f*(x+.00058*(1-np.exp(-x*86)))
 y=np.sin(phase)+.39*np.sin(phase*1.506+.07)+.14*np.sin(phase*2.001)+.09*np.sin(phase*3.97)
 y=filt(np.tanh(y*2),3500);y*=np.exp(-x*8.9)*fade(x,.0019,.079)
 add(melo,t,y,.245*v,p)
def bell(t,n,v=.6,p=0,rate=1):
 x=tt(1.74);ph=T*x*hz(n)
 y=sum(q*np.sin(ph*r)*np.exp(-x*k*rate) for q,r,k in [(1,1,3.82),(.32,2.002,4.6),(.163,3.008,7),(.147,4.095,5.2),(.098,5.4,26)])
 y*=fade(x,.0028,.22)
 add(melo,t,y,v*.215,p)
def chord(t,ns,d,vol):
 x=tt(d*bt)
 for i,n in enumerate(ns):
  ph=T*hz(n)*x;y=sum(np.sin(ph*r+.06*np.sin(x*8)) for r in [.994,1,1.005])/3+.18*np.sin(2*ph)
  y=y*np.exp(-x*.98)*fade(x,.079,.24)
  add(pad,t,y,.076*vol,[-.46,.48,-.26,.26][i%4])
def splash(t,vol):
 x=tt(.92);add(fx,t,noise(x,5950,17900)*np.exp(-x*6)*fade(x,.0008,.19),vol*.146,-.17)
def slide(t,strength=1,d=.37,pan=0):
 x=tt(d);f=x/d;env=np.sin(PI*f)**2.48
 y=noise(x,350,3200)*.65+noise(x,130,740)*1.06+.072*np.sin(T*d*(320*f-121*f*f))
 add(fx,t-d*.64,y*env*1.1,.46*strength,pan)
def thud(t,v=.7):
 x=tt(.26);tune=T*(74*x+.98*(1-np.exp(-x*103)))
 y=(np.sin(tune)+.67*np.sin(tune*1.48))*np.exp(-x*22)+noise(x,300,3900)*.93*np.exp(-x*58)
 add(fx,t,y*fade(x,.001,.025),v*.378,-.12)
def crowdFx(t,length,v=.8):
 x=tt(length)
 for pan in [-.81,.81]:
  y=noise(x,300,2070)*.44+noise(x,650,830)*.56
  for n in range(27):
   f=R.uniform(313,591);y+=.009*np.sin(T*f*x+R.random()*8+3*np.sin(T*x*(1+R.random()*3)))
  y*=fade(x,.168,length*.68)*np.exp(-x/length)
  add(crowd,t,y,.49*v,pan)
def impact(t):
 x=tt(.39);u=noise(x,1820,7300)*.46+noise(x,320,1280)*.72
 y=(.66*np.exp(-x*26)+.45*np.exp(-((x-.056)/.036)**2)+.23*np.exp(-((x-.153)/.07)**2))*u
 add(fx,t,y*fade(x,.002,.05),.56,.23);rim(t+.03,.82,-.47)
def rise(t,d):
 x=tt(d);ph=T*196*d*(2**(2*x/d)-1)/(2*np.log(2));y=noise(x,3600,9900)*.28+np.sin(ph)*.08+np.sin(ph*1.01)*.06
 add(fx,t-d,y*fade(x,.1,.027)*(x/d)**2,.6,.31)
# The Ukrainian Shchedryk cell, in F minor. Four notes occupying three beats. Independent arrangement and recording.
for barNo in [0,4,8,12,16,22,26,30,33]:
 t=barNo*bar;parts=4 if barNo not in [26,30,33] else 2
 for j in range(parts):
  root=[65,65,65,65][j]
  for k,(u,m) in enumerate([(0,3),(1,2),(1.5,3),(2,0)]):
   onset=t+(3*j+u)*bt
   if 49.83<=onset<52.9 or onset>=59: continue
   vv=[1,.68,.62,.88][k]
   if barNo in [0,4,30,33] or j%2==0:bell(onset,root+m+12,.65*vv,(-1)**k*.31)
   if barNo not in [4,30]:cow(onset,root+m,vv*(1 if barNo!=0 else .67),.08*(-1)**j)
   if j==3:bell(onset+bt*.5,root+m,.47*vv,-.42)
for i in range(36):
 t=i*bar
 bs=[29,25,32,27][i%4]
 notes=[[53,56,60,65],[49,53,56,65],[56,60,63,68],[51,55,58,65]][i%4]
 if i in [18,19,28,29,30,31,32]:bs=29;notes=[53,56,60,65]
 if i not in [19,29,30,32,35]:chord(t,notes,4,.92)
 if i in [0,1,2,3,4,5,18,19,28,29,30,31,32]:
  if i in [0,2,4,5,18,28,31]:
   kick(t,.91);bass(t,bs,2.3,.81)
   if i in [0,2,4,28]:rim(t+bt*2,.83,-.27);clap(t+bt*2,.65)
   if i==5:kick(t+2.5*bt,.63)
  if i in [3,5,19,29,32]:
   for k in range(8):
    if i==19 and k>=6:continue
    rim(t+(2+k*.25)*bt,.24+.064*k,.35);hat(t+(2+k*.25)*bt,.54)
   rise(t+bar,.75)
  if i in [18,19,28,29,30,31,32]:
   for j in range(4):
    rim(t+j*bt,.85 if j==0 else .51,-.36 if j%2 else .36)
    if j==0:bell(t,77 if i%2 else 72,.43)
  continue
 if i==35:
  kick(t);bell(t,77,.88);bass(t,29,3,.88,-5);bell(t+.42,80,.45);continue
 pattern=[(0,1.39),(1.5,.68),(2.75,1.12)] if i%2==0 else [(0,.71),(.75,1.15),(2.5,.54),(3.27,.64)]
 if i in [7,17,27]:pattern=[(0,1.2),(1.5,.41),(2,.3),(2.5,.39)]
 for j,(p,d) in enumerate(pattern):
  kick(t+bt*p,.91 if j else 1);bass(t+bt*p,bs+(12 if p==2.5 and i%4==1 else 0),d,.95,7 if j==len(pattern)-1 and i%4==3 else 0)
 for j in [1,3]:
  clap(t+bt*j,.78);rim(t+bt*(j-.25),.76,-.3)
 for j in range(8):
  hat(t+bt*j/2,.55 if j%2==0 else .84,j in [3,7],.48 if j%2==0 else -.28)
 if i%2:
  for j in [1.25,1.75,2.25,3.75]:rim(t+bt*j,.58,.26)
 if i in [7,11,15,17,23,27,34]:
  for j,n in enumerate([72,70,68,67]):cow(t+bt*(3+j*.25),n,.63,(-1)**j*.23,.26)
for i in [0,4,6,8,10,12,14,16,18,19.75,22,24,26,28,30,33,34.5]:slide(i*bar,.64 if i%4 else .94,.29 if i in [10,12,24,26] else .43)
for i in [0,6,8,14,19.75,22,28,33]:splash(i*bar,.89)
for i in [6,10,16,22,33]:rise(i*bar,1.38)
for at,go in [(6,1.1),(7,.8),(10,1.96),(12,1.94),(16,2.11),(19.75,1.45),(24,1.98),(26,1.59)]:
 pt=at*bar+go
 thud(pt-(.65 if at<=7 else 1.15),1);impact(pt);crowdFx(pt,1.16 if at<=7 else 1.77,.81)
for i in [0,8,14,22,33,34.5]:crowdFx(i*bar,2.15,.68)
for t in [31.45,35.28,46.68,47.06,51.22,54.98]:rim(t,1.3);bell(t,84 if t<46 else 77,.5)
# Short synchronized low end tuck under each attack. Spacious reverbs and ping-pong delay.
voice,s=sf.read('voice.wav');assert s==sr
def rms(y):return 10*np.log10(np.mean(y*y)+1e-10)
def gain(y,db):return y*10**((db-rms(y))/20)
ef=tt(.806)
for ch in [0,1]:
 h=noise(ef,450,8900)*np.exp(-6.5*ef)*fade(ef,.007,.28);h=h/np.sqrt(h@h)
 q=melo[:,ch].copy()
 melo[:,ch]+=.21*fftconvolve(q,h)[:L]
 for tm,amp in [(bt*.75,.156),(1.5*bt,.117)]:
  delay=round(sr*tm);melo[delay:,1-ch]+=amp*q[:-delay]
side=np.clip(sosfilt(butter(2,6,fs=sr,output='sos'),np.abs(voice))*15.9,0,1)
side=np.maximum(side,np.roll(side,-3700))[:,None]
music=gain(drums,-19.2)+gain(sub,-18.5)+gain(melo,-21.9)+gain(pad,-26)
music=music*(1-.364*side)
eff=(gain(crowd,-30)+gain(fx,-27.9))*(1-.245*side)
result=(music+eff)*.47+voice[:,None]*1.11
result=1.05*np.tanh(result/1.05)
result[-8800:]*=np.linspace(1,0,8800)[:,None]
print('voz',rms(voice),'rhythm',rms(music*.47),'all',rms(result),'max',np.amax(abs(result)))
sf.write('mix.wav',result,sr,subtype='PCM_24')
song=music/(1-.364*side)+eff
song=np.tanh(song*.86)*.87
song[-8800:]*=np.linspace(1,0,8800)[:,None]
sf.write('track.wav',song,sr,subtype='PCM_24')
