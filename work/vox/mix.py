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
# A quiet marimba and felt-piano ostinato. Let the middle passage breathe.
bh=.6
verse=[[38,53,57,60,64,69],[34,53,57,62,65,69],[41,53,57,60,64,67],[36,52,55,60,62,67]]
lift=[[41,53,57,60,64,69],[36,52,55,60,64,67],[38,53,57,60,65,69],[34,53,57,62,65,72]]
for k in range(30):
    on=k*4*bh
    row=(verse if k<15 else lift)[k%4]
    if k==29:row=[41,53,57,60,65,69]
    quiet=(10<=k<=15)
    softchord(on,row,1.3 if quiet else 1)
    piano(on,row[0],.059,2.48)
    for n in (1,2,3):piano(on+.019*n,row[n],.022,1.56,(-.32 if n%2 else .29))
    if quiet:
        for delta,j in [(.83,4),(2.42,3)]:piano(on+delta*bh,row[j]+(12 if k in (12,15) else 0),.031,1.65,.21)
    elif k<29:
        for m,(delta,j) in enumerate([(.52,3),(1.46,4),(2.04,2),(2.72,5),(3.49,3)]):
            if k%4==1 and m in (0,3):continue
            piano(on+delta*bh,row[j]+(12 if (k%4==2 and j==4) else 0),[.038,.037,.029,.031,.026][m],1.12,.38*np.cos(m*4))
        if k>=1:
            kick(on,.075);kick(on+bh*2,.047)
            if k%2==1:kick(on+bh*2.77,.035)
            for p in [1,3]:
                z=T(.125)
                put(ns(.125,420,2900)*np.exp(-z*44)*(1-np.exp(-z*600)),on+p*bh,.015,.27,music)
            for h in [.49,1.54,2.51,3.5]:
                z=T(.06)
                put(ns(.06,6800,11500)*np.exp(-z*81),on+h*bh,.007,-.39,music)
    else:piano(on+.14,72,.032,2.5,.2)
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
for i,s in enumerate(scenes):
    u=s['s'];beats1=beats(s)
    if i:paper(u,.73 if i in [4,5,6] else .93)
    if i not in [4,7,11,2]:swipe(u+.32,.41,.014)
    if i==0:
        for k in range(5):tick(u+.2+k,1590 if k%2 else 1100)
        for b in beats1[1:]:pop(b,.078,315)
    if i==1:
        bell(u+.25,83,.092,-.25);bell(u+.408,88,.071,-.18)
        pop(beats1[1],.08);pop(beats1[2]+.46,.087,318);swipe(beats1[2]+.94,.54)
    if i==2:
        for z in [1.,1.22,1.48,1.69,1.75,1.83,1.96]:
            pop(u+z,.1 if z<1.4 else .047,200+rng.random()*130,rng.uniform(-.6,.6))
        for j in range(4):bell(beats1[2]+j*.18,84-j*3,.047,.37-j*.17)
    if i==3:
        for z in [.34,1.56]:swipe(u+z,.51,.024)
        paper(beats1[2]-.21,.7);bell(beats1[2]+2.02,76,.055,.21)
    if i==4:
        for k in range(6):tick(u+.43+k,1290+k%2*300)
    if i==5:
        for k in range(9):swipe(u+k*.23,.13,.018)
        paper(beats1[2]-.21,.58)
    if i==6:
        pop(beats1[1]-.46,.049,602);pop(beats1[2]-.18,.063,712)
        bell(beats1[2]+1.02,72,.035)
    if i==7:
        for k in range(3):pop(u+.77+.52*k,.098,220+32*k)
        swipe(beats1[1]+.37,.45,.019)
    if i==8:
        for k,b in enumerate([beats1[1],beats1[1]+.9,beats1[2]]):
            swipe(b,.37,.025);pop(b+.34,.036,458+127*k)
    if i==9:
        for k in range(3):tick(beats1[1]+k*.65,1620)
        bell(beats1[2],81,.059);swipe(beats1[2]+.47,.55)
    if i==10:
        for k in range(3):paper(u+.18+k*.78,.55)
        for k in range(4):pop(beats1[1]+.18*k,.044,365+k*67)
    if i==11:
        for k,b in enumerate([beats1[1]-.1,beats1[1]+1,beats1[2]]):bell(b,[69,72,77][k],.046,.1)
# Keep words up front and give the voice a very short room reflection.
fade=np.minimum(1,np.maximum(0,(length-t)/1.23))**1.2
music*=fade[:,None]
for delay,level,pan in [(.032,.034,.48),(.051,.026,-.4),(.071,.014,.65)]:put(vo,delay,level,pan)
for name,q in [('music',music),('fx',fx),('vo',vo)]:print(name,'dB rms / peak',20*np.log10(np.mean(q*q)**.5),np.max(abs(q)))
mix=vo[:,None]+music*.91+fx*.88
sf.write('audio/mix.wav',np.clip(mix,-.997,.997),sr,subtype='PCM_24')
