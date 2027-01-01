"""Eclipses between A and B? Remove the 10.6-h curve sector by sector, fold on 14.674 d, look at every phase, plus planted dips."""
import numpy as np
from quad import phase
T,F,S=np.load('lc.npy');p=phase(T);R=np.full(len(T),np.nan)
for s in np.unique(S):
    for h in(0,1):
        m=S==s;mid=np.median(T[m]);m&=(T>mid)==bool(h)
        if m.sum()<200:continue
        x=(T[m]-T[m].mean())/10;A=np.c_[np.vander(x,4)]+0;B=np.c_[[np.cos(2*np.pi*k*p[m]) for k in range(1,16)]].T;C=np.c_[[np.sin(2*np.pi*k*p[m]) for k in range(1,16)]].T;X=np.c_[A,B,C,B[:,:3]*x[:,None],C[:,:3]*x[:,None]];g=np.ones(m.sum(),bool)
        for _ in range(4):
            k=np.linalg.lstsq(X[g],F[m][g],rcond=None)[0];r=F[m]-X@k;sd=1.48*np.median(abs(r[g]));g=abs(r)<4*sd
        R[m]=r
ok=np.isfinite(R)&(abs(R)<.05);T,R=T[ok],R[ok];print('points',len(T),'scatter',1.48*np.median(abs(R)))
def scan(R,P=14.6743):
    f=((T-2002.9)/P)%1;b=(f/.005).astype(int);n=np.bincount(b,minlength=200);m=np.array([np.median(R[b==k]) for k in range(200)]);return m*1e6
m=scan(R);i=np.argsort(m)[:4];print('lowest 1.8-h bins (ppm)',[(round(k*.005,3),round(m[k])) for k in i],'scatter of bins',round(1.48*np.median(abs(m-np.median(m)))))
for d in(.0005,.001,.002):
    f=((T-2002.9)/14.6743)%1;Q=R-d*(abs(f-.3)<.005);m2=scan(Q);print('planted %.0f ppm'%(d*1e6),'found',np.round(m2[58:62]),'lowest bin',m2.argmin())
np.savetxt('eclbins.csv',np.c_[np.arange(200)*.005+.0025,m],fmt='%.4f',delimiter=',',header='phase,ppm',comments='')
