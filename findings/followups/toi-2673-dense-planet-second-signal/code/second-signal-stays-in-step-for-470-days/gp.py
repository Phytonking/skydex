"""Could wandering spots copy a wave that keeps its beat? Made-up speeds: inner planet + spots (spin 10.86 or 21.72 d, lifetime tau) + noise; how often is the single 10.86-d wave as good?"""
import csv,numpy as np,spd as S,act as A
from multiprocessing import Pool
v=A.o('v'); e=A.o('e'); t=S.t; g=A.g; I=A.I; P1=S.cs(S.P1); base=np.c_[I,P1]; dt=t[:,None]-t[None]; fr=np.arange(1/11.4,1/10.3,1/6000.)
def score(y):
    S.e=e; L0=S.lnL(y,base)[0]; B=[S.lnL(y,np.c_[base,S.cs(1/x)])[0]-L0 for x in fr]; j=int(np.argmax(B)); c=S.cs(1/fr[j]); q=np.quantile(t[g==0],[.34,.67]); pt=np.where(g==1,3,np.digitize(t,q)); own=np.concatenate([P1]+[((pt==k)[:,None]*np.c_[np.ones(len(t)),c]) for k in range(4)],1); off=np.c_[P1,(pt[:,None]==np.arange(4)).astype(float),c]; return B[j],S.lnL(y,own)[0]-S.lnL(y,off)[0]
def sim(a):
    kind,tau,s=a; r=np.random.default_rng(s); amp=7.3/np.sqrt(2)
    if kind=='planet': y=7.3*np.cos(2*np.pi*(t/10.86+r.random()))
    else:
        P=10.86 if kind=='spin 10.86' else 21.72; eta=.5; K=amp**2*np.exp(-dt**2/2/tau**2-np.sin(np.pi*dt/P)**2/2/eta**2)+1e-6*np.eye(len(t)); y=np.linalg.cholesky(K)@r.normal(size=len(t))
    y=y+7.6*np.cos(2*np.pi*t/S.P1)+r.normal(0,np.hypot(e,2.9)); return (kind,tau)+score(y)
if __name__=='__main__':
    o=score(v); print('real: wave gains %.1f, own wave per piece better by %.1f (6 more numbers)'%o); J=[('planet',0,s) for s in range(100)]+[(k,T,s) for k in ('spin 10.86','spin 21.72') for T in (20,40,80,160,400) for s in range(100)]
    with Pool(9) as p: Q=p.map(sim,J,chunksize=5)
    for k in dict.fromkeys((a[0],a[1]) for a in Q): x=np.array([a[2:] for a in Q if (a[0],a[1])==k]); print('%-11s lifetime %3d d: gain median %.1f, per-piece median %.1f | as strong AND as steady as real: %d of 100 (strong %d, steady %d)'%(*k,*np.median(x,0),((x[:,0]>=o[0])&(x[:,1]<=o[1])).sum(),(x[:,0]>=o[0]).sum(),(x[:,1]<=o[1]).sum()))
