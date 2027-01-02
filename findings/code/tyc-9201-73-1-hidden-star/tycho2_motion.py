# reweight the chains with the long-term motion from Tycho-2 (about 1900 to 1991): -39.9+-2.4, 50.0+-2.3 mas/yr
import sys,json,math,numpy as np; I='5221093125556586752'; A0=sys.argv; 
for KIND in('dark','star'):
    sys.argv=['o',I,KIND,'1']; import importlib,sys as _s; _s.path[:0]=['lib','wob','hvy']; import o as Q; importlib.reload(Q); O=Q.O
    A=np.load(f'wob/o_{I}_{KIND}.npy'); A=A[np.random.default_rng(1).choice(len(A),min(2500,len(A)),False)]; d,s=Q.d,Q.s; PM=[]
    for r in A:
        P,e,T=r[1],r[2],r[3]-2017.5; M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); c=Q.N.rob(M,d['y'],s)[0]; PM.append(c[3:5])
    PM=np.array(PM); z=((PM-[-39.9,50.])/[2.4,2.3]); W=np.exp(-.5*(z**2).sum(1)); q=lambda x,w:[round(float(np.sort(x)[np.searchsorted(np.cumsum(w[np.argsort(x)])/w.sum(),p)]),2) for p in(.025,.16,.5,.84,.975)]
    print(KIND,'pm range',np.percentile(PM,[2.5,50,97.5],axis=0).round(1).tolist(),'mean weight (evidence factor) %.3f'%W.mean(),'eff',int(W.sum()**2/(W**2).sum()))
    for n,k in(('P',1),('e',2),('m2',4),('K',7),('q',6)): print('  ',n,q(A[:,k],np.ones(len(A))),'->',q(A[:,k],W))
