"""The pulsations as a clock. If an unseen star swings KIC 9092496 every 94.18 d, all waves arrive early and late together. Fit: all waves (size, phase, pace free) plus one common delay with the period of the dips. Dips themselves are left out.
On a round orbit the star is at the far side when the companion is in front of it: the delay must peak at the dips (positive 'cos')."""
import numpy as np,sys,os;import lc;from lc import *;from multiprocessing import Pool
S=86400.
def base(t,y,fr):
    M=design(t,fr);p=np.linalg.lstsq(M,y,rcond=None)[0];n=len(fr);x=t-t.mean();D=2*np.pi*x[:,None]*(M[:,:n]*p[n:]-M[:,n:]*p[:n]);dL=(M[:,:n]*p[n:]-M[:,n:]*p[:n])@(2*np.pi*np.array(fr));J=np.hstack([M,D,np.ones((len(t),1))]);J/=np.linalg.norm(J,axis=0);Q=np.linalg.qr(J)[0];return Q,dL
def delay(t,y,Q,dL,per):
    w=2*np.pi*(t-T0)/per;X=-dL[:,None]*np.c_[np.cos(w),np.sin(w)]/S;X=X-Q@(Q.T@X);r=y-Q@(Q.T@y);N=X.T@X;b=np.linalg.solve(N,X.T@r);e=(r-X@b).std()*np.diag(np.linalg.inv(N))**.5;return b,e       # seconds
def planted(a):
    t,y,fr,am,ph,per=a;M=design(t,fr);p=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@p;tau=am*np.cos(2*np.pi*(t-T0)/per-ph)/S;x=t-tau;x0=t.mean();A=2*np.pi*np.outer(x-x0,fr);y2=np.hstack([np.cos(A),np.sin(A)])@p+r;Q,dL=base(t,y2,fr);return delay(t,y2,Q,dL,per)[0]
PER=np.array([p for p in np.r_[np.geomspace(45,85,24),np.geomspace(104,200,24)]])
def one(a):
    col,N,win=a;t,y,q=load(col,win);m=abs(phase(t))>.75*DUR;t,y=t[m],y[m];fr,am,mod,r=waves(t,y,N);Q,dL=base(t,y,fr);b,e=delay(t,y,Q,dL,P);o=np.array([delay(t,y,Q,dL,p)[0] for p in PER]);pl=[planted((t,y,fr,A,0.,P)) for A in(0,60,120)]
    return a,b,e,o,r.std(),pl,dL.std(),(t,y,fr)
if __name__=='__main__':
    J=[('PDCSAP_FLUX',40,4.),('PDCSAP_FLUX',20,4.),('PDCSAP_FLUX',60,4.),('PDCSAP_FLUX',80,4.),('PDCSAP_FLUX',40,10.),('SAP_FLUX',40,4.)]
    with Pool(6) as p:R=p.map(one,J,chunksize=1)
    for a,b,e,o,s,pl,d,_ in R:print('%-12s %d waves, slow terms %g d: delay cos %+.0f sin %+.0f s, formal error %.0f; other periods scatter %.0f (cos) %.0f (sin), largest %.0f; left-over %.0f ppm; planted 0/60/120 s come back as %s'%(*a,*b,e[0],o[:,0].std(),o[:,1].std(),np.hypot(*o.T).max(),s,' / '.join('%+.0f,%+.0f'%tuple(x) for x in pl)))
    np.savetxt('other.csv',np.c_[PER,R[0][3]],fmt='%.2f,%.1f,%.1f',header='trial period d,delay cos s,delay sin s',comments='')
