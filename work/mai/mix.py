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
# A small jazz waltz of two-note responses in a 4/4 pulse
route=[[41,53,57,60,64,67,69,72],[40,52,55,59,62,67,71,74],[38,50,53,57,60,64,69,72],[43,50,55,59,62,65,69,71]]
for k in range(25):
 a=2.4*k;glide=k in (0,2,3,6,11,12,17,18,19,22,24)
 notes=route[[0,1,2,3,0,1,2,3,0,2,3,1,2,3,0,1,2,3,0,1,3,0,1,3,0][k]]
 for j in (1,2,3,4):pad(a-.2,notes[j],3.85,.013 if j<4 else .008,[-.45,.45,.25,-.26][j-1])
 piano(a,notes[0],.06,2.9)
 for j,n in enumerate([2,3,6,4,5,3,5,4]):
  if glide and j%2:continue
  b1=a+j*.3+(j%2)*.053
  piano(b1,notes[n]+(12 if j==3 and k%2==1 else 0),(.036 if j%2==0 else .022),1.25,.38*np.sin(j*2.44))
 if not glide:
  for n in range(4):
   kick(a+n*.6,.062 if n%2==0 else .033)
   pluck(a+.6*n,notes[0]+12,.37,.029,.2)
   if n%2==1:
    y=T(.19);put(ns(.19,800,4200)*np.exp(-y*24)*np.minimum(1,y/.005),a+.6*n,.013,-.16,music)
   x=T(.078);put(ns(.078,4600,9100)*np.exp(-x*61),a+.6*n+.306,.006,-.31,music)
for i,s in enumerate(scenes):
 u=s['s'];c=beats(s)
 if i in (1,2,3,4,5,6,7,8,10):paper(u,.71)
 if i in (0,2,5,8,9):swoop(u+.12,.64,.02);hit(u+.11,.088)
 if i==0:
  clank(.18,1.68,.045);clank(.26,1.53,.025);swipe(1.7,.48,.017)
 if i==1:
  bell(u+.27,69,.051);bell(u+.53,74,.026)
 if i==2:
  for k in range(2):pop(c[k+1],.056,399+k*166,.34*(-1)**(k+1))
 if i==3: swipe(u+.18,.34,.031);clank(c[1],2,.041);clank(c[1]+.13,2.44,.038)
 if i==4:clank(c[1],1.65,.026)
 if i in (5,7):
  for k in range(5):tick(u+.37+.093*k,970+k*91)
  swipe(c[1],.48,.018)
 if i==6:
  for k in range(4):clank(u+1.49+.34*k,1.54+.21*k,.03)
 if i==8:bell(c[1],76,.042)
 if i==9:paper(u,.83);swipe(c[1],.4,.021)
 if i==10:
  for j in range(3):bell(u+.5+.80*j,[72,76,79][j],.043)
  piano(c[2]+.45,72,.062,1.3)
for delay,level,pan in [(.035,.029,.48),(.05,.026,-.4)]:put(vo,delay,level,pan)
fade=np.minimum(1,np.maximum(0,(length-t)/1.06))**1.2
music*=fade[:,None];fx*=fade[:,None]
for name,q in [('music',music),('fx',fx),('vo',vo)]:print(name,'dB rms / peak',20*np.log10(np.mean(q*q)**.5),np.max(abs(q)))
mix=vo[:,None]+music*.84+fx*.79
sf.write('audio/mix.wav',np.clip(mix,-.997,.997),sr,subtype='PCM_24')
