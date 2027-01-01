"""Wrong-orbit race, free-period search and planted planets, spot numbers held at the best fit. python wrong.py hep|hp|..."""
import sys,numpy as np
from multiprocessing import Pool
from gp import *
U=sys.argv[1] if len(sys.argv)>1 else 'hep'; d=load(U); t,v,e,I=d; X=design(t,I); L0,h=best(*d,X); C=cho_factor(cov(t,e,I,h),lower=True)
def gain(y,base,a):
    """best-fitting swing and its chi2 gain for columns a on top of the columns base"""
    X=np.c_[a,base]; CX=cho_solve(C,X); B=np.linalg.inv(X.T@CX); m=B@(CX.T@y); n=a.shape[1]; S=B[:n,:n]; return m[:n],S,m[:n]@np.linalg.solve(S,m[:n])
def one(a):
    s,n,p=a; g=np.random.default_rng(s); P0=PL[p][0]; base=design(t,I,pl='bcdef'.replace(p,'')); o=[]
    while len(o)<n:
        P=P0*np.exp(g.uniform(-.18,.18))
        if abs(P/P0-1)<.01 or any(abs(P/PL[q][0]-1)<.01 for q in PL): continue
        m,S,x=gain(v,base,-np.sin(2*np.pi*(t-g.uniform(0,P))/P)[:,None]); o.append(m[0]/S[0,0]**.5)
    return o
def scan(F):
    b=design(t,I,pl='def'); return [gain(v,b,np.c_[np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)])[2] for f in F]
def scan2(F):
    b=design(t,I,pl='bdef'); return [gain(v,b,np.c_[np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)])[2] for f in F]
def scan3(F):
    b=design(t,I,pl='cdef'); return [gain(v,b,np.c_[np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)])[2] for f in F]
def plant(a):
    s,n,K=a; g=np.random.default_rng(s); o=[]; m=solve(*d,h,X)[1]; clean=v-X[:,:2]@m[:2]
    for _ in range(n):
        P=g.uniform(3.2,7.5)
        if min(abs(P/PL[q][0]-1) for q in'bc')<.02: continue
        a=-np.sin(2*np.pi*(t-g.uniform(0,P))/P)[:,None]; q,S,_=gain(clean+K*a[:,0],design(t,I,pl='def'),a); o.append((q[0],S[0,0]**.5))
    return o
if __name__=='__main__':
    print(U,len(t),'nights; spot numbers',np.exp(h).round(2))
    with Pool(9) as p:
        for q in'bcdef':
            m,S,x=gain(v,design(t,I,pl='bcdef'.replace(q,'')),design(t,I,pl=q)[:,:1]); z=m[0]/S[0,0]**.5; N=np.concatenate(p.map(one,[(s,1000,q) for s in range(9)])); print(f'{q}: K {m[0]:.2f}+-{S[0,0]**.5:.2f} = {z:.1f} sigma; 9000 wrong orbits: best {N.max():.1f}, as good {int((N>=z).sum())}, their spread {N.std():.2f}')
            m,S,x=gain(v,design(t,I,pl='bcdef'.replace(q,'')),np.c_[design(t,I,pl=q)[:,:1],np.cos(2*np.pi*(t-PL[q][1])/PL[q][0])]); print('   quarter-phase part %.2f+-%.2f m/s; swing peaks %.3f+-%.3f of an orbit from the transit clock'%(m[1],S[1,1]**.5,np.arctan2(m[1],m[0])/2/np.pi,S[1,1]**.5/m[0]/2/np.pi))
        F=np.arange(1/15.,1/2.,1/(t[-1]-t[0])/5); 
        for nm,f in(('none of b, c in the model',scan),('b in the model',scan2),('c in the model',scan3)):
            x=np.concatenate(p.map(f,np.array_split(F,90))); o=[]; y=x.copy()
            for _ in range(6): k=y.argmax(); o.append('%.4f d (%.0f)'%(1/F[k],y[k])); y[abs(F-F[k])<.0015]=0
            print('free search 2-15 d,',nm,':',', '.join(o)); np.savetxt(f'd/scan_{U}_{f.__name__}.csv',np.c_[1/F,x],delimiter=',',fmt='%.5f')
        for K in(1.8,2.1): r=np.array(sum(p.map(plant,[(s,40,K) for s in range(9)]),[])); print(f'planted {K} m/s: got {r[:,0].mean():.2f}, scatter {r[:,0].std():.2f}, claimed error {r[:,1].mean():.2f}')
