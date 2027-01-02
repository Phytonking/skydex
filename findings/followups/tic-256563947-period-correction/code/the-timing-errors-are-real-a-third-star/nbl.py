"""Curved paths of ordinary neighbour stars in Gaia: gain of a third-order bend (six size constants fewer choices than an orbit) against a straight path, same for TIC 256563947."""
import glob,numpy as np
from ap import load,base
from scipy.optimize import minimize
def f(D,deg):
    u=D[:,0];s,c=np.sin(D[:,1]),np.cos(D[:,1]);A=base(D)
    for k in range(2,deg+1):A=np.c_[A,s*u**k,c*u**k]
    def l(n):
        w=1/np.hypot(D[:,4],abs(n)+1e-4);z=np.linalg.lstsq(A*w[:,None],D[:,3]*w,rcond=None)[0];return (((D[:,3]-A@z)*w)**2).sum()-2*np.log(w).sum()
    r=min((minimize(lambda q:l(q[0]),[x],method='Nelder-Mead') for x in(.01,.05,.2)),key=lambda r:r.fun);return r.fun,abs(r.x[0])
R=[]
for p in['d/tic/EPOCH_ASTROMETRY_X.csv']+sorted(glob.glob('d/ac/*.csv')):
    d,i=p.rsplit('/',1);i=i.split('_')[-1][:-4]
    try:D=load(i,d)
    except Exception:continue
    if len(D)<50:continue
    a,b,c=f(D,1),f(D,2),f(D,3);R.append((i,a[0]-c[0],a[0]-b[0],a[1],c[1]))
t=R[0];N=sorted(R[1:],key=lambda r:-r[1]);print('TIC 256563947: gain bend %.1f, third order %.1f, scatter %.3f -> %.3f mas'%(t[2],t[1],t[3],t[4]));print(len(N),'neighbours, gain of third order: median %.1f highest'%np.median([r[1] for r in N]),' '.join('%.1f (scatter %.3f -> %.3f)'%(r[1],r[3],r[4]) for r in N[:5]))
