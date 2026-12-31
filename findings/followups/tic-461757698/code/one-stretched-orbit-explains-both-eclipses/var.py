"""Leave parts out, other edge darkening, single eclipse times"""
import numpy as np,phot as F
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
p0=np.load('d/phot.npy')[0,1:]; sl={}; o=0
for d in F.D: sl[d[0]]=np.arange(o,o+len(d[1])); o+=len(d[1])
tail=np.arange(o,o+5)
def go(a):
    n,drop,u=a; F.U=u; i=np.concatenate([v for k,v in sl.items() if k not in drop]+[tail]); c,p=F.fit(p0,i,40); F.U=.5; return n,c,F.show(p)
def one(a):
    n,s=a; d=next(x for x in F.D if x[0]==n); b=[]
    def f(dt,idx=None):
        p=p0.copy(); j=d[4]; k=['T12','T38','T65','T102','T103'].index(n); m=F.lost(p,d[1]-dt,p[j])*p[7]*p[11+k]; r=d[2]+m; w=1/(1+(r/d[3]/3)**2); r=r-(0 if n=='T12' else (r*w).sum()/w.sum()); z=(r/d[3])**2; z=9*np.log1p(z/9); return z.sum() if idx is None else z[idx].sum()
    g=np.random.default_rng(s); idx=None if s==0 else g.integers(0,len(d[1]),len(d[1])); return n,s,minimize_scalar(lambda x:f(x,idx),bounds=(-.08,.08),method='bounded').x*1440
if __name__=='__main__':
    J=[('all',(),.5),('no ASAS-SN',('ASAS-SN',),.5),('no Gaia',('Gaia',),.5),('no T12',('T12',),.5),('no T103',('T103',),.5),('no T12, T103',('T12','T103'),.5),('no T102',('T102',),.5),('edge .3',(),.3),('edge .65',(),.65)]
    with Pool(9) as p: O=p.map(go,J,chunksize=1); Q=p.map(one,[(n,s) for n in ('T12','T38','T65','T102','T103') for s in range(41)],chunksize=5)
    for x in O: print('%-14s %.1f %s'%x)
    for n in ('T12','T38','T65','T102','T103'): v=[x[2] for x in Q if x[0]==n]; print(n,'late by %.1f +- %.1f min'%(v[0],np.std(v[1:])))
    import datetime as dt
    t=np.linspace(0,33.0528,400001)+p0[0]; h=F.lost(p0,t,p0[9]); f=h>1e-3; e=np.flatnonzero(np.diff(f.astype(int))); T=(t[e]-p0[0]); print('eclipse edges, days from tA',np.round(T,3)); B=(T[1]+T[2])/2; print('B middle %.4f length %.2f h; A %.2f h; deepest loss in G %.3f %.3f'%(B,(T[2]-T[1])*24,(T[0]+33.0528-T[3])*24,h[:5].max(),h[(t-p0[0]>5)&(t-p0[0]<25)].max()))
    for k in range(39,44):
        for n,x in (('A',0),('B',B)): print(n,dt.datetime(2014,12,8,12)+dt.timedelta(days=float(p0[0]+k*p0[1]+x)))
