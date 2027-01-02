"""If the wobble of the eclipse times is light travel time, the speed of the pair on every Gaia date follows from TESS alone. Fit one number: f = swing seen / swing predicted (1 = light travel, 0 = none)."""
import sys,wob
from twin import *
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
JIT=float(sys.argv[2]) if len(sys.argv)>2 else 0.   # extra date-to-date scatter of the real spectra, from jit.py
FG=np.arange(-2,2.6,.5)
def curve(y,key,t):
    """period, and speed of the pair [km/s] at times t from the wobble in minutes"""
    ps=1/np.linspace(*{94:(1/95.6,1/92.9),189:(1/193.,1/186.5)}[key],300);p=ps[np.argmin([wob.fit(y,q)[0] for q in ps])];c,z=wob.fit(y,p);a=2*np.pi/p
    return p,c,np.hypot(z[3],z[4]),60*C*a/86400*(z[3]*np.cos(a*t)-z[4]*np.sin(a*t))
def ffit(F,v,x0):
    """parabola through the fits at each f, K1 K2 free"""
    c=[];n=len(F.t);x=np.array(x0,float)
    for f in FG:
        for _ in range(3):_,g,H=F.solve(*x,dv=f*v,jac=True);x=x+np.clip(np.linalg.solve(H[n:,n:],g[n:]),-10,10)
        c.append(F.solve(*x,dv=f*v))
    c=np.array(c);i=c.argmin();i=min(max(i,1),len(FG)-2);q=np.polyfit(FG[i-1:i+2],c[i-1:i+2],2);return -q[1]/2/q[0],c
def fake(t,D,F,K,dv,rng,sc):
    o=[]
    for j,(lw,W,Q,q) in enumerate(D):
        sn=F.sn[j];m=sum(w*np.interp(lw-v/C,LG,F.z) for w,v in((F.a,dv[j]-K[0]*sn),(1-F.a,dv[j]+K[1]*sn)))*W;y=m+rng.normal(0,sc,len(lw));o.append((lw,W,Q,y-Q@(Q.T@y)))
    return o
def job(a):
    kind,key,src,seed=a;t,D=data();F=Twin(t,D);c0,x,_=F.best();sc=np.sqrt(c0/sum(len(d[0]) for d in D));y=wob.Y[src];p,cw,amp,v=curve(y,key,t);rng=np.random.default_rng(seed)
    if kind=='real':f,c=ffit(F,v,x);return a,p,amp,np.abs(v).max(),f,(c-c.min())/sc**2
    # made-up spectra with a true share, and the wobble measured again with new errors
    true={'light':1.,'none':0.}[kind];D2=fake(t,D,F,x,true*v+rng.normal(0,JIT,len(t)),rng,sc);y2=y+rng.normal(0,1,len(y))*wob.E*max(1,np.sqrt(cw/(len(y)-6)));p2,_,am2,v2=curve(y2,key,t);f,c=ffit(Twin(t,D2),v2,x);return a,p2,am2,0,f,(c-c.min())/sc**2
if __name__=='__main__':
    n=int(sys.argv[1]);J=[('real',k,s,0) for k in(94,189) for s in('mean','QLP','pixels')]+[(m,k,'mean',i) for k in(94,189) for m in('light','none') for i in range(n)]
    with Pool(8) as p:R=p.map(job,J,1)
    i0,i1=list(FG).index(0),list(FG).index(1)
    for a,p,am,v,f,c in R[:6]:print(a[:3],'period %.2f wobble %.2f min, predicted swing %.1f km/s | share seen %.2f | chi2 by share'%(p,am,v,f),dict(zip(FG,c.round(1))),'| chi2(1)-chi2(0) %.1f'%(c[i1]-c[i0]))
    for k in(94,189):
        for m in('light','none'):q=[(r[4],r[5][i1]-r[5][i0]) for r in R if r[0][0]==m and r[0][1]==k];f,d=np.array(q).T;print(k,'made-up, truth:',m,'| share found median %.2f, middle 68%% %.2f to %.2f, all %.2f to %.2f | chi2(1)-chi2(0) median %.1f, lowest %.1f highest %.1f'%(np.median(f),*np.percentile(f,[16,84]),f.min(),f.max(),np.median(d),d.min(),d.max()),'sets',len(f))
