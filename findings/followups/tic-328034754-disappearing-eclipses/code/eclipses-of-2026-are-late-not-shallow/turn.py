"""When will the eclipses end? The finding's model, cos(tilt) = a + b cos(phase + 2 pi t / P), on a full grid of a, b, phase and P, with the finding's tilts, and the year 2026 in three versions."""
import numpy as np
from multiprocessing import Pool
TAB=[(2022.706,86.20,.13),(2022.782,86.25,.12),(2024.195,88.11,.27),(2024.719,87.18,.18),(2024.795,87.10,.18),(2022.67,86.26,.21),(2023.66,89.21,.36),(2024.68,87.50,.23),(2025.60,87.85,.44)]
ON16=(2016.64,86.0,.5);OFF=np.array([2017.54,2018.5,2019.77,2020.5,2021.3,2021.8]);LIM=np.cos(np.radians(82.3));OUT=np.cos(np.radians(82.))
A=np.arange(-.5,.501,.01);BB=np.arange(.02,.66,.01);PH=np.arange(0,2*np.pi,2*np.pi/120);PP=np.exp(np.linspace(np.log(6),np.log(40),90));F=np.arange(2026.9,2041,.05)
def one(a):
    P,data,sys=a;t=np.array([d[0] for d in data]);c=np.cos(np.radians([d[1] for d in data]));e=np.hypot([d[2] for d in data],sys)*np.pi/180
    X=A[:,None,None,None]+BB[None,:,None,None]*np.cos(PH[None,None,:,None]+2*np.pi*(t-2017)/P);q=(((abs(X)-c)/e)**2).sum(-1)
    Y=abs(A[:,None,None,None]+BB[None,:,None,None]*np.cos(PH[None,None,:,None]+2*np.pi*(OFF-2017)/P));q+=(np.maximum(LIM-Y,0)**2).sum(-1)/(.5*np.pi/180)**2
    k=np.argwhere(q<q.min()+18);o=[]
    for i,j,l in k:
        y=abs(A[i]+BB[j]*np.cos(PH[l]+2*np.pi*(F-2017)/P));z=np.where(y>OUT)[0];o.append((q[i,j,l],F[z[0]] if len(z) else 2041,P))
    return np.array(o)
if __name__=='__main__':
    with Pool(8) as p:
        for sys in(.3,.6,1.):
            for nm,x in(("the finding's 10.5% in 2026, read as the depth",[(2026.5,84.0,.5)]),('no value for 2026',[]),('our 2026 (27%, tilt 86.5)',[(2026.5,86.5,.5)]),('our halves of 2026 (86.5, 87.5)',[(2026.25,86.5,.6),(2026.75,87.5,.6)])):
                R=np.concatenate(p.map(one,[(P,TAB+[ON16]+x,sys) for P in PP]));m=R[:,0].min();w=np.exp(-.5*(R[:,0]-m));i=np.argsort(R[:,1]);c=np.cumsum(w[i])/w.sum();v=[R[i,1][np.searchsorted(c,u)] for u in(.025,.16,.5,.84,.975)];g=lambda a:w[a].sum()/w.sum()
                print('extra error %.1f deg, %-48s best misfit %.1f for %d | end of the eclipses (below 2%%): %.1f (68%% %.1f-%.1f, 95%% %.1f-%.1f) | share before 2027.65: %.2f, later than 2029: %.2f | cycle %.1f years (%.1f-%.1f)'%(sys,nm,m,len(TAB)+1+len(x),v[2],v[1],v[3],v[0],v[4],g(R[:,1]<=2027.65),g(R[:,1]>2029),*[np.sort(R[:,2])[np.searchsorted(np.cumsum(w[np.argsort(R[:,2])])/w.sum(),u)] for u in(.5,.16,.84)]),flush=True)
