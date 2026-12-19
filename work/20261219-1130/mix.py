import numpy as np,soundfile as sf,json,math
from scipy.signal import butter,sosfilt
from pathlib import Path
vo,sr=sf.read('audio/voice.wav',dtype='float32')
rng=np.random.default_rng(149)
scenes=json.loads(Path('times.json').read_text())
mins=len(vo)
t=np.arange(len(vo))/sr
length=len(vo)/sr
music=np.zeros((len(t),2),dtype='float32')
fx=np.zeros_like(music)
def T(d):return np.arange(round(sr*d))/sr
def put(y,on,gain,pan=0,b=fx):
    off=round(on*sr)
    start=max(0,off); stop=min(mins,off+len(y))
    if stop<=start:return
    ch=np.array([math.sqrt(1-pan),math.sqrt(1+pan)])*.85
    b[start:stop,:]+=y[start-off:stop-off,None]*gain*ch
def ns(d,lo,hi):
    v=rng.normal(size=len(T(d)))
    a=sosfilt(butter(2,[lo,hi],btype='bandpass',fs=sr,output='sos'),v)
    return a/(np.std(a)+1.e-8)
def f(n):return 440*2**((n-69)/12)
def snd(n,d=1.15,tau=.33,soft=1):
    x=T(d);freq=f(n);w=2*np.pi*freq*x
    a=(1-np.exp(-x/.004))*np.exp(-x/tau)*np.minimum((d-x)/.08,1.)
    return a*(.78*np.sin(w)+.12*np.sin(w*1.0034)+.31*np.sin(w*2.002)*np.exp(-x*6)+.19*soft*np.sin(3.003*w)*np.exp(-x*8)+.09*soft*np.sin(5.026*w)*np.exp(-x*9))
def piano(on,n,gain=.046,d=1.45,pan=0):
    m=snd(n,d,d/4.7,.65)
    put(m,on,gain,pan,music)
    put(m,on+.232,gain*.17,-pan,music)
    put(m,on+.354,gain*.08,pan,music)
def kick(on,strength):
    x=T(.31); w=2*np.pi*(51*x+100*(1-np.exp(-x*33))/33)
    put(np.sin(w)*np.exp(-x*18)*(1-np.exp(-x/.004)),on,strength,0,music)
def softchord(on,row,bright):
    x=T(3.35)
    env=np.minimum(x/.54,1)*np.minimum(1,(3.35-x)/1.36)
    for j,n in enumerate(row[1:4]):
        w=x*f(n)*2*np.pi
        put((np.sin(w)+.43*np.sin(w*1.0023))*env,on,.006*bright,[-.43,0,.43][j],music)
def pop(t,amp=.055,pitch=430,pan=.08):
    z=T(.13);put(np.sin(2*np.pi*(pitch*z*.72-pitch*.006*np.exp(-z*93)))*np.exp(-z*35)*np.minimum(1,z*900),t,amp,pan)
    put(ns(.13,150,1400)*np.exp(-z*56),t,.37*amp,pan)
def bell(t,n,amp=.075,pan=0):
    put(snd(n,1.3,.23),t,amp,pan)
    put(snd(n+12,1.3,.26,.8),t,.22*amp,-pan)
def paper(t,amt=1):
    z=T(.36)
    env=np.sin(z/.36*np.pi)**1.7*(.7+.24*np.sin(z*48))
    put(ns(.36,160,2100)*env,t-.055,.032*amt,-.25)
    put(ns(.36,1600,7500)*env,t-.041,.014*amt,.32)
    for j in range(10):
        x=T(.043);a=.24*rng.random()
        put(ns(.043,700,6900)*np.exp(-x*142),t+a,amt*.027,rng.uniform(-.4,.4))
    pop(t+.23,amt*.056,175)
def swipe(t,d=.39,gain=.019):
    x=T(d);env=np.minimum(1,x/.04)*np.minimum(1,(d-x)/.06)
    put(ns(d,1700,5600)*env*(.61+.26*np.sin(x*36)+.11*np.cos(x*106)),t,gain,.1)
def tick(t,a):
    x=T(.062)
    put((ns(.062,2900,6100)+.72*np.sin(x*2*np.pi*a))*np.exp(-x*85),t,.046,.27)
def beats(s):return [o['s'] for o in s['captions']]
def hit(u,amp=.16):
 x=T(1.38)
 p=2*np.pi*(x*46+81*(1-np.exp(-x*32))/32)
 put((np.sin(p)+.32*np.sin(p*1.998)+.21*np.sin(3*p))*np.minimum(1,x/.005)*np.exp(-x*4.2),u,amp)
 put(ns(1.38,91,320)*np.minimum(1,x/.01)*np.exp(-x*6.6),u,amp*.22)
def swoop(u,l=.68,a=.032):
 x=T(l);env=np.sin(x*np.pi/l)**2
 put(ns(l,180,1430)*env,u-.6*l,a,-.46)
 put(ns(l,370,1900)*env,u-.45*l,a*.55,.56)
def clank(u,p=.85,amp=.065):
 x=T(.56)
 z=(np.sin(x*2*np.pi*491*p)+.22*np.sin(x*2*np.pi*1213*p)+.31*np.sin(x*2*np.pi*1789*p)+.19*np.sin(x*2*np.pi*2283*p)+.17*np.sin(x*2*np.pi*81*p))
 put(z*np.exp(-x*12.4)*np.minimum(1,x/.001),u,amp,-.07)
 put(ns(.56,260,2800)*np.exp(-x*50),u,amp,.07)
 put(ns(.56,190,990)*np.exp(-x*86),u+.043,amp*.67,.29)
def pluck(u,n,d,amt,pan=.03):
 x=T(d)
 w=x*2*np.pi*f(n)
 p=np.sin(w)+.4*np.sin(2*w)+.2*np.sin(3*w)+.11*np.sin(4*w)+.039*np.sin(6*w)
 env=np.minimum(x/.012,1)*np.minimum((d-x)/.08,1)*np.exp(-3.05*x/d)
 put(env*p,u,amt,pan,music)
def pad(u,n,d,a,pan):
 x=T(d)
 w=x*2*np.pi*f(n)
 p=.52*np.sin(w+.13*np.sin(x*33))+.27*np.sin(w*1.004)+.22*np.sin(w*.997)+.13*np.sin(w*2.002)+.071*np.sin(w*3+.07*np.sin(x*3))
 env=np.minimum(x/.56,1)*np.minimum((d-x)/.75,1)*(.9+.1*np.sin(2*np.pi*x*2))
 put(p*env,u,a,pan,music)
# Original 80 bpm miniature. Warm 6/9 chords answer a sparse music-box theme.
changes=[[36,48,55,59,62,64,67,71],[33,45,52,55,60,64,67,69],[29,41,53,57,60,64,67,72],[31,43,50,55,57,62,65,71]]
for m in range(20):
 u=3*m
 ns1=changes[[1,2,3,2,0,3,0,2,3,1,2,3,1,2,3,1,2,0,3,0][m]]
 level=.64 if m in (9,10,11) else 1
 for j in (2,3,4,5):pad(u-.20,ns1[j],4.15,.014*level,.23*(-1)**j)
 piano(u,ns1[0]+12,.052*level,2.55,-.12)
 pluck(u,ns1[0],2.65,.049*level,.09)
 if m not in (6,7,8,9,10,16,19):
  for z,n in enumerate(([3,4,5,2,3,5,4,6],[4,3,6,5,3,4,6,5])[m%2]):
   at=u+.375*z
   if z in (1,4): continue
   piano(at,ns1[n]+(12 if z==6 else 0),(.031 if z%2==0 else .023)*level,1.17,.35*(-1)**z)
  for k in range(4):
   if k%2==0:kick(u+.75*k,.058)
   else:
    a=T(.3);put(ns(.3,700,5300)*np.exp(-a*19)*(1-np.exp(-a*340)),u+.75*k,.013,.26,music)
   a=T(.087);put(ns(.087,4360,8712)*np.exp(-a*64),u+.75*k+.377,.006,-.3,music)
def musicbox(at,amp=1):
 for j,n in enumerate([76,79,74,72,71,67]):
  dt=[.0,.4,.75,1.5,1.86,2.25][j]
  bell(at+dt,n,.044*amp,-.3+.1*j);piano(at+dt,n-12,.036*amp,1.31,-.15)
musicbox(scenes[4]['s']+1.42,1.05);musicbox(scenes[9]['s']+.16,.94)
for i,s in enumerate(scenes):
 u=s['s'];c=beats(s)
 if i in (1,2,3,4,5,6,7,8,9,10):paper(u,.72)
 if i in (0,1,3,7,9,10):swoop(u+.19,.64,.024);hit(u+.13,.09)
 if i==0:
  for j in range(7):tick(.12+.086*j,930+35*j)
  pop(1.31,.045,329)
 if i==1:
  for j in range(3):pop(u+.67+j*.46,.038,280+j*99,-.4+.4*j)
 if i==2:
  for j in range(7):tick(u+.62+j*.16,740+64*j)
  swipe(c[1],.42,.024);hit(c[1]+.23,.079)
 if i==3:clank(u+.53,.63,.041);clank(u+.93,.78,.047)
 if i==4:bell(c[0]+.35,72,.041)
 if i==5:
  swoop(c[1]+.22,.91,.018);pop(c[2],.069,530)
 if i==6:swipe(c[1]+.15,.57,.015)
 if i==7:swipe(c[1]+.21,.6,.03)
 if i==8:
  for j in range(2):pop(c[j]+.31,.044,360+190*j)
 if i==10:
  for j in range(5):bell(u+.51+j*.183,60+2*j,.033,-.4+.182*j)
  piano(c[-1]+.26,72,.062,1.34)
  piano(c[-1]+.56,79,.038,1.24)
for delay,level,pan in [(.035,.029,.48),(.05,.026,-.4)]:put(vo,delay,level,pan)
fade=np.minimum(1,np.maximum(0,(length-t)/1.06))**1.2
music*=fade[:,None];fx*=fade[:,None]
for name,q in [('music',music),('fx',fx),('vo',vo)]:print(name,'dB rms / peak',20*np.log10(np.mean(q*q)**.5),np.max(abs(q)))
mix=vo[:,None]+music*.84+fx*.79
sf.write('audio/mix.wav',np.clip(mix,-.997,.997),sr,subtype='PCM_24')
