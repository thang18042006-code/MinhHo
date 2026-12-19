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
# 120 bpm. A minor repeating figure with chromatic lifts, played by short strings and prepared keys.
chords=[[38,45,53,57,64,65,69],[34,41,53,57,62,65,69],[31,43,50,58,62,65,67],[33,45,52,55,61,64,67]]
for k in range(30):
 u=2*k
 j=[0,0,3,0,1,2,3,3,0,0,1,1,2,3,0,2,1,2,3,0,1,2,3,0,1,3,3,3,0,0][k]
 row=chords[j]
 if k in [26,27,28,29]:continue
 intense=k in [8,9,14,15,16,17,18,19,20,21,22]
 quiet=k in [5,10,11,23,24,25]
 for z in range(3):
  pad(u-.31,row[2+z],3.01,.015 if intense else .012,[-.36,.5,.02][z])
 if not quiet:
  for z,delta in enumerate([0,.75,1,1.75]):
   pluck(u+delta,row[0] if z!=3 else row[1],.69 if z%2==0 else .31,.063 if z%2==0 else .041)
   pluck(u+delta+.004,row[0]+12,.41,.02,-.3)
  kick(u,.083 if intense else .067);kick(u+1,.062)
  if k%3==1:kick(u+1.76,.042)
  for h in [0.25,.75,1.25,1.75] if intense else [.75,1.75]:
   x=T(.088);put(ns(.088,5500,11000)*np.exp(-x*64),u+h,.008,-.39,music)
  for h in [.5,1.5]:
   x=T(.18);put(ns(.18,500,5100)*np.exp(-x*33)*np.minimum(1,x*650),u+h,.019 if intense else .011,.19,music)
  for z,idx in enumerate([3,4,5,4,2,4,3,4]):
   if not intense and z%2==1:continue
   pluck(u+z*.25,row[idx],.32,.017 if z%2 else .023,-.2 if z%2 else .32)
 else:
  piano(u,row[0],.068,2.25);piano(u+.38,row[3],.047,1.93,-.35)
 if k%4 in [0,2] or intense:
  piano(u+.012,row[5],.037,1.88,.35)
  piano(u+.76,row[4],.036,1.48,-.33)
  if k%2==0:piano(u+1.52,row[3],.031,1.23,.38)
for n,p in [(38,0),(57,.28),(53,-.36),(64,.47)]:pad(55.15,n,4.9,.031 if n==38 else .018,p)
for u,n in [(55.28,38),(55.31,50),(55.34,57),(55.39,65),(56.27,64),(57.17,57),(58.28,62),(58.31,38),(58.33,45),(58.34,53)]:
 piano(u,n,.068 if n<45 else .045,2.56,.11)
for u in [0,16.05]:
 d=2.94 if u<1 else 4.05
 x=T(d);env=np.minimum(x/.062,1)*np.minimum((d-x)/.65,1)
 p=2*np.pi*(84*x+x*x*7.34+np.sin(x*4)*.32)
 put((np.sin(p)+.4*np.sin(p*2.014)+.29*np.cos(p*3.07))*env,u,.026,-.32)
 put(ns(d,85,620)*env,u,.02,.29)
 swoop(u+d-.31,.74,.029)
for i,o in enumerate(scenes):
 u=o['s']
 if i in (1,2,3,5,6,7,10):paper(u,.82)
 if i in (0,1,3,5,7,8,10):hit(u+.11,.14)
 if i in (1,5,6,8,10):swoop(u,.77,.027)
clank(.041,.54,.042);pop(1.48,.09,217)
clank(2.96,1.06,.062);hit(2.96);paper(3.52,.54)
bell(6.51,74,.047)
swipe(8.61,.31,.011);paper(11.26,.55)
swoop(13.56,1.42,.024);paper(12.83,.5)
clank(19.18,.62,.048);hit(19.19,.17)
clank(20.85,1.06,.068);clank(21.74,.58,.053)
for k in range(5):tick(22.97+.5*k,1160 if k%2 else 980)
swoop(24.33,.32,.018);paper(24.5,.57)
swoop(29.61,2.6,.014)
clank(30.8,1.58,.032)
pop(33.61,.078,346);pop(34.99,.081,217);swipe(35.51,.68,.012)
swipe(36.54,.55,.013);pop(36.2,.073,237)
clank(39.14,2.61,.035)
for z in range(6):
 u=39.1+.805*z
 swoop(u,.35,.014)
 if z%2==1:bell(u,86-z,.024)
for j in range(5):
 u=44.81+.88+j*.93
 tick(u-.077,1703);clank(u,.68+j*.026,.046 if j<4 else .061)
swoop(51.89,1.8,.026)
for j in range(3):
 u=52.8+j*.74
 hit(u,.102);hit(u+.207,.065)
hit(55.44,.18);swipe(55.57,.41,.012);paper(58.18,.66)
for delay,level,pan in [(.035,.039,.48),(.051,.023,-.4),(.071,.017,.65)]:put(vo,delay,level,pan)
fade=np.minimum(1,np.maximum(0,(length-t)/1.23))**1.2
music*=fade[:,None]
fx*=fade[:,None]
for name,q in [('music',music),('fx',fx),('vo',vo)]:print(name,'dB rms / peak',20*np.log10(np.mean(q*q)**.5),np.max(abs(q)))
mix=vo[:,None]+music*.82+fx*.84
sf.write('audio/mix.wav',np.clip(mix,-.997,.997),sr,subtype='PCM_24')
