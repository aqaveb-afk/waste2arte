import numpy as np, json, subprocess
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; DUR=54.0; rng=np.random.default_rng(2027)
N=int(SR*DUR); out=np.zeros((N+SR*4,2))
def filt(x,kind,fc,o=2): return sosfilt(butter(o,fc,kind,fs=SR,output='sos'),x)
def boom(size=1.0, crack=True, far=False):
    n=int(SR*2.6); t=np.arange(n)/SR
    b=filt(rng.standard_normal(n),'low',140 if not far else 110,2)*np.exp(-t/0.45)*3.2
    f0=rng.uniform(48,70); b+=np.sin(2*np.pi*(f0*t-9*t*t).clip(0))*np.exp(-t/0.28)*0.9
    b+=filt(rng.standard_normal(n),'band',[250,1800],2)*np.exp(-t/0.05)*(0.9 if not far else 0.15)
    b+=filt(rng.standard_normal(n),'band',[180,750],2)*np.exp(-t/0.16)*(1.7 if not far else 0.8)
    if crack and not far:
        c=np.zeros(n); k=rng.poisson(90*size)
        pos=(0.18+rng.exponential(0.45,k)).clip(0,2.3); amp=rng.uniform(0.2,1,k)*np.exp(-pos/0.9)
        for p,a in zip(pos,amp):
            i=int(p*SR); L=int(SR*0.004); c[i:i+L]+=a*rng.standard_normal(L)*np.exp(-np.arange(L)/(SR*0.0012))
        b+=filt(c,'high',2200,2)*1.3
    if far: b=filt(b,'low',900,2)
    return b*size
# eco de campo aberto
ir=rng.standard_normal(int(SR*1.4))*np.exp(-np.arange(int(SR*1.4))/(SR*0.35)); ir=filt(ir,'low',1800,2); ir[0]=0; ir/=np.abs(ir).sum()**0.5*6
def add(t,x,g=1.0,pan=None):
    pan=rng.uniform(0.3,0.7) if pan is None else pan
    x=x+fftconvolve(x,ir)[:len(x)]*0.8
    i=int(t*SR); n=min(len(x),len(out)-i)
    out[i:i+n,0]+=x[:n]*g*np.cos(pan*np.pi/2); out[i:i+n,1]+=x[:n]*g*np.sin(pan*np.pi/2)
def onsets(L):
    L=np.array(L); ev=[]; last=-9
    for i in range(3,len(L)):
        r=L[i]-L[i-3]
        if r>max(1.2,0.12*L[i-3]) and i-last>9: ev.append((i/30,min(1.0,0.45+r/12))); last=i
    return ev
luz=json.load(open('luz2.json')); ev=[]
for nm,off in [('c1',0),('c6',30.0)]:
    o=onsets(luz[nm]); print(nm,len(o),[round(a,1) for a,_ in o]); ev+=[(off+a,s) for a,s in o]
for t,s in ev: add(t+0.03,boom(0.7+0.5*s),0.55)
# fogo ao longe nas cenas de infografia (por detrás)
t=5.2
while t<29.0:
    if not 24.8<t<29.0: add(t,boom(rng.uniform(0.5,1.0),far=rng.random()<0.5),0.42)
    t+=rng.uniform(0.7,1.9)
t=42.1
while t<52.5: add(t,boom(rng.uniform(0.6,1.0),far=rng.random()<0.4),0.3); t+=rng.uniform(0.6,1.5)
# salva da meia-noite (28,5 = «2027»)
for k in range(6): add(29.0+k*0.17+rng.uniform(0,.05),boom(rng.uniform(0.9,1.3)),0.5)
# tiques da contagem (5..1)
for k in range(5):
    n=int(SR*0.09); tt=np.arange(n)/SR; tk=np.sin(2*np.pi*(1320 if k<4 else 1760)*tt)*np.exp(-tt/0.02)*0.35
    i=int((25.0+k*0.8)*SR); out[i:i+n]+=tk[:,None]
fx=out[:N]; fx/=np.abs(fx).max(); fx*=0.8
fx.astype(np.float32).tofile('fx.raw')
