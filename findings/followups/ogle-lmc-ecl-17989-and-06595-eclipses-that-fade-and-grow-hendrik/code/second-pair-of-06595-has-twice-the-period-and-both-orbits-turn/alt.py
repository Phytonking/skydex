"""Simpler orbits for 06595: which parts are needed? And how well is the swing period known?"""
import numpy as np,orb06 as O
from scipy.optimize import least_squares
from multiprocessing import Pool
Z=np.load('d/o_0.npy'); q0=Z[0,1:]
def fitfix(a):
    fix,p=a; fr=[i for i in range(13) if i not in fix]; p=np.clip(p,O.LO+1e-6,O.HI-1e-6).copy()
    for i,v in fix.items(): p[i]=v
    def f(v): q=p.copy(); q[fr]=v; return O.res(q)
    try: s=least_squares(f,p[fr],bounds=(O.LO[fr],O.HI[fr]),x_scale=O.XS[fr],loss='cauchy',f_scale=3,max_nfev=60)
    except Exception: return 9e9,p
    p[fr]=s.x; return 2*s.cost,p
if __name__=='__main__':
    T={'full':{}, 'no turn':{8:0.}, 'constant tilt':{10:0.,11:38.,12:0.}, 'constant tilt, no turn':{8:0.,10:0.,11:38.,12:0.},'round orbit':{6:0.,7:0.,8:0.}}
    for v in (20,25,30,50,70,100,140): T['swing %d yr'%v]={11:float(v)}
    J=[]; 
    for n,f in T.items():
        for s in range(9):
            p=O.start(900+s) if s>=6 else q0+np.random.default_rng(s).normal(0,2 if s>2 else .3,13)*O.XS
            if 'constant' in n: p[9]=.15*np.random.default_rng(s).uniform(0,1)
            J.append((n,(f,p)))
    with Pool(9) as p: R=p.map(fitfix,[j[1] for j in J],chunksize=1)
    B={}
    for (n,_),r in zip(J,R):
        if n not in B or r[0]<B[n][0]: B[n]=r
    x=np.arange(-35,60,.02)
    for n,(c,q) in B.items():
        k=np.abs(O.cosi(q,x))<(q[2]+q[3])/(1-q[6]**2)*(1+0*x); j=np.flatnonzero(np.diff(k.astype(int))); print('%-24s misfit %.1f (+%.1f) e %.3f turn %.2f deg/yr tilt %.1f to %.1f deg r1+r2 %.3f changes'%(n,c,c-B['full'][0],q[6],np.degrees(q[8]),*np.degrees(np.arcsin(np.clip([q[9]-abs(q[10]),q[9]+abs(q[10])],-1,1))),q[2]+q[3]),' '.join(('-' if k[i] else '+')+'%.1f'%O.yr(x[i]) for i in j[:8]))
    np.save('d/alt.npy',np.array([np.r_[c,q] for c,q in B.values()])); np.save('d/best06.npy',B['full'][1])
