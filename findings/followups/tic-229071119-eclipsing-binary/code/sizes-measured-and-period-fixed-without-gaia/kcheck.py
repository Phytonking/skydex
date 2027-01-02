"""How firm are the swings? Only wide or only narrower visits, leave-out draws, and planted orbits with random label swaps."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from rvd import load,res,model,mass
D=load();x0=np.load('x.npy');J=1.45
def fit(D,jit=J):
    f=lambda x:np.r_[res(x,D,True,jit),(x[0]-21.528937)/.00001]
    return least_squares(f,x0,x_scale=[1e-5,.1,.01,.01,1,1,1]).x
def boot(s):
    g=np.random.default_rng(s);return fit(D[g.integers(0,len(D),len(D))])
def plant(s):
    g=np.random.default_rng(s);a,b=model(x0,D[:,0]);E=D.copy();u=a+g.normal(size=len(D))*np.hypot(D[:,2],J);v=b+g.normal(size=len(D))*np.hypot(D[:,4],J);k=g.random(len(D))<.5;E[:,1]=np.where(k,v,u);E[:,3]=np.where(k,u,v);return fit(E)
def say(n,x):print('%s: K %.2f %.2f e %.4f w %.1f masses x sin3i %.3f %.3f'%(n,x[4],x[5],np.hypot(x[2],x[3]),np.degrees(np.arctan2(x[3],x[2]))%360,*mass(x)))
if __name__=='__main__':
    x=fit(D);say('all visits, clock of the eclipses',x);A=res(x,D,True,J);print('misfit %.1f for %d with %.2f km/s added'%((A**2).sum(),2*len(D)-6,J));np.save('xf.npy',x)
    d=abs(D[:,1]-D[:,3]);say('apart by more than 68 km/s (%d)'%(d>68).sum(),fit(D[d>68]));say('apart by less than 75 km/s (%d)'%(d<75).sum(),fit(D[d<75]))
    with Pool(8) as p:
        for n,f in(('visits drawn with replacement',boot),('planted orbits, random swaps',plant)):
            X=np.array(p.map(f,range(200)));M=np.array([mass(q) for q in X]);e=np.hypot(X[:,2],X[:,3]);print(n,'K %.2f+-%.2f %.2f+-%.2f e %.4f+-%.4f masses %.3f+-%.3f %.3f+-%.3f, star 1 heavier in %.3f'%(X[:,4].mean(),X[:,4].std(),X[:,5].mean(),X[:,5].std(),e.mean(),e.std(),M[:,0].mean(),M[:,0].std(),M[:,1].mean(),M[:,1].std(),(M[:,0]>M[:,1]).mean()))
