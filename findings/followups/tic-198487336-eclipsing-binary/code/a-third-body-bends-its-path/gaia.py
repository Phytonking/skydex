"""What Gaia's positions alone allow: best orbit at each period, size of the light path, and the lightest third star (dark, pair of 1.5 to 2.1 suns)."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from outer import S as Sky,kepl,load,elements
G=Sky(load('X','d/tic'));SG=.01
def one(P):
    f=lambda q:G.lnl((P,q[0],2000+q[1]*P),SG) if 0<=q[0]<.9 else 1e9
    b=min((minimize(f,[e,k],method='Nelder-Mead',options=dict(initial_simplex=[[e,k],[e+.1,k],[e,k+.06]],maxiter=300)) for e in(.05,.4,.75) for k in np.arange(0,1,.125)),key=lambda r:r.fun);x=(P,b.x[0],2000+b.x[1]*P);z,r,w=G.lin(x,SG);e=elements(z);return P,((r*w)**2).sum(),b.x[0],e[0]/z[2],e[1],z[2]
def mass(a,P,M):
    m=.2
    for _ in range(200):m=(a**3/(P/365.25)**2*(M+m)**2)**(1/3)
    return m
if __name__=='__main__':
    z,r,w=G.lin(None,SG);print('straight path: chi2 %.1f for %d passes'%(((r*w)**2).sum(),len(r)))
    with Pool(5) as p:
        for P,c,e,a,i,par in p.imap(one,(800,1200,1400,1600,1700,1800,1900,2000,2200,2500,3000,4000,6000,10000,20000)):print('P %5d chi2 %.1f e %.2f light path %.3f au tilt %.0f parallax %.3f | lightest third star %.2f to %.2f suns'%(P,c,e,a,i,par,mass(a,P,1.5),mass(a,P,2.1)),flush=True)
