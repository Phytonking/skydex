"""Controls: (1) blind period search in the 45 single speeds and with shuffled speeds; (2) copies of the data with a known light share of the pair, put through the joint fit."""
import numpy as np,wide
from wide import *
al,av=np.arange(NA),np.arange(NV);JA,JV=.231,.0001
PS=1/np.linspace(1/3000,1/30,700)
def chi(v,s,X):
    w=1/s;A=X*w[:,None];y=v*w;p=np.linalg.lstsq(A,y,rcond=None)[0];return ((y-A@p)**2).sum()
def blind(seed):
    v=V[1].copy();s=V[2].copy();t=V[0]*365.25
    if seed:i=np.random.default_rng(seed).permutation(NV);v,s=v[i],s[i]
    c0=chi(v,s,np.ones((NV,1)));b=[]
    for P in PS:x=2*np.pi*t/P;b.append(chi(v,s,np.array([np.ones(NV),np.cos(x),np.sin(x),np.cos(2*x),np.sin(2*x)]).T))
    k=int(np.argmin(b));return c0,c0-b[k],PS[k]
def plant(a):
    L,seed,q,plx=a;rng=np.random.default_rng(seed);x=q.copy();P=np.exp(x[0]);a3=x[7]/KM*P*np.sqrt(1-x[1]**2)/(2*np.pi)/np.sqrt(1-x[5]**2);ap=x[8]/np.sqrt(1-x[5]**2);x[6]=(a3-L*(a3+ap))*(plx+.053)
    o=[]
    E=kepler(2*np.pi*((d['t']-x[2])/P%1),x[1]);X,Y=np.cos(E)-x[1],np.sqrt(1-x[1]**2)*np.sin(E);c,s,C,Z=np.cos(x[3]),np.sin(x[3]),np.cos(x[4]),np.sin(x[4]);ci=x[5];y=x[6]*(np.sin(d['psi'])*((c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y)+np.cos(d['psi'])*((c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y))+plx*d['f']
    E=kepler(2*np.pi*((V[0]-x[2])/P%1),x[1]);n=2*np.arctan2(np.sqrt(1+x[1])*np.sin(E/2),np.sqrt(1-x[1])*np.cos(E/2));vv=x[7]*(np.cos(n+x[3])+x[1]*np.cos(x[3]))
    oy,ov=d['y'].copy(),V[1].copy();d['y'][:]=y+rng.normal(size=NA)*np.hypot(d['s'],JA);V[1][:]=vv+rng.normal(size=NV)*V[2]
    c,z=fit((x,JA,JV,al,av,'ave'));model(z,JA,JV,al,av,'a');m=mass(z,model.plx);d['y'][:]=oy;V[1][:]=ov;return np.r_[L,m]
if __name__=='__main__':
    with Pool(9) as p:
        r=p.map(blind,range(0,301),chunksize=10);print('speeds: constant chi2 %.0f, best gain %.0f at %.0f d;'%r[0],'shuffled: highest gain of 300 %.0f, median %.0f'%(max(x[1] for x in r[1:]),np.median([x[1] for x in r[1:]])))
        q=min(p.map(fit,[([np.log(3.55),.29,T,3.05,O,s*.83,2.14,9,1.13],JA,JV,al,av,'ave') for s in(1,-1) for T in(-1.3,-.6,0,1,2) for O in(0,1,2,3,4,5)]),key=lambda r:r[0])[1]
        print('start',np.round(q,3));R=np.array(p.map(plant,[(L,s,q,1.314) for L in(0.,.05,.1,.2,.4) for s in range(40)],chunksize=5))
        for L in(0.,.05,.1,.2,.4):z=R[R[:,0]==L];print('planted share',L,'found',np.round(np.percentile(z[:,6],[16,50,84]),3),'M3',np.round(np.percentile(z[:,1],[16,50,84]),2))
        tr=mass(q,1.314);print('truth M3',tr[0])
