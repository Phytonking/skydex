# search for a short wobble on top of the smooth curve of each star
import json,sys; sys.path[:0]=['lib','wgh','hvy']; import numpy as np,math,orbit as O,random; from f import rows
from concurrent.futures import ProcessPoolExecutor as X
D=json.load(open('hvy/f.json')); S=D['S']; s={o['a'] for o in S}; random.seed(2); K=random.sample([o for o in D['Q'] if 'fo' in o and o['a'] not in s and abs(o['fo']-o['x'])<.02 and o['rm']<1.5 and min(o['n'])>28],25)
def one(a):
    i,tag=a; d=O.reduce_epochs(rows(i))
    if d is None: return None
    B=O.base(d,3); y=d['y']; s=np.hypot(d['s'],.05); k=np.ones(len(y),bool)
    for _ in range(4):
        c,_c=O.lsq(B[k],y[k],1/s[k]); r=(y-B@c); q=1.4826*np.median(np.abs(r[k]-np.median(r[k]))); k=np.abs(r)<max(6*q,1)
    w=1/s[k]; Bw=B[k]*w[:,None]; Q,_=np.linalg.qr(Bw); r0=y[k]*w; r0=r0-Q@(Q.T@r0); c0=r0@r0; n=k.sum(); S_,C_=np.sin(d['psi'][k])*w,np.cos(d['psi'][k])*w; t=d['t'][k]
    if n<20: return None
    best=(1e99,0); F=np.arange(1/2.0,1/.008,1/(5*np.ptp(t)))
    for f in F:
        c,s2=np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t); M=np.array([S_*c,S_*s2,C_*c,C_*s2]).T; M=M-Q@(Q.T@M); p,*_=np.linalg.lstsq(M,r0,rcond=None); ch=float(np.sum((r0-M@p)**2))
        if ch<best[0]: best=(ch,f,p)
    z=((c0-best[0])/4)/(best[0]/(n-13)); return tag,i,n,math.sqrt(c0/(n-9)),z,365.25/best[1],float(np.hypot(*best[2][:2])+0),float(np.std((y-B@np.linalg.lstsq(B[k]*w[:,None],y[k]*w,rcond=None)[0])[k]))
if __name__=='__main__':
    J=[(o[k],('HEAVY ' if (o['zo']>0)==(k=='b') else 'mate  ')) for o in S for k in'ab']+[(o[k],'ctrl') for o in K for k in'ab']
    with X() as x: R=[r for r in x.map(one,J) if r]
    print('control F',np.round(np.percentile([r[4] for r in R if r[0]=='ctrl'],[50,84,95,100]),1),'control rms',np.round(np.percentile([r[7] for r in R if r[0]=='ctrl'],[16,50,84]),2))
    for r in R:
        if r[0]!='ctrl': print(r[0],r[1],f"n{r[2]} redchi {r[3]:.1f} F {r[4]:.1f} P {r[5]:.2f} d  residual {r[7]:.2f} mas")
