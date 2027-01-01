"""How steep are the edges? A hidden pair of stars of similar size gives slanted edges; a small body gives steep ones. Central crossing; half-hour exposures included."""
import numpy as np
from multiprocessing import Pool
from lc import *
import shape as s
def f(k):
    b=(-1,)
    for L in np.arange(10,22,.5):
        for dt in(-.03,-.015,0,.015,.03):
            N=D=0
            for n,x,r,q,_ in s.W:m=-tr(x-dt,L/24,0,k);m=m-q@(q.T@m);N+=m@r;D+=m@m
            b=max(b,(N*N/D,L,dt*24))
    return k,*b
if __name__=='__main__':
    fk=np.array([amp(windows(s.t,s.y,w=s.w,off=o)) for o in np.linspace(1.5,P0-1.5,60)]);e0=1.4826*np.median(abs(fk-np.median(fk)));den=sum(((-tr(x,13.4/24,.3)+q@(q.T@tr(x,13.4/24,.3)))**2).sum() for _,x,_,q,_ in s.W);sg2=e0**2*den
    with Pool(9) as p:R=p.map(f,[.0125,.05,.1,.15,.2,.25,.3,.4,.5,.6,.8])
    m=max(r[1] for r in R)/sg2
    for k,c,L,dt in R:print(f'size ratio {k}: best length {L:.1f} h, edge {k/(1+k)*L:.1f} h, chi2 above the best {m-c/sg2:.1f}')
