"""Are errors from drawing visits again honest? The same recipe on invented sets with known speeds, and the fit with the light share held near the value from the eclipses."""
import numpy as np,multiprocessing as mp
from boot import *
def fitp(G,F=F0,sel=None,l1=.5,sl=.05):
    f=lambda x:solve(x[0]*G,-x[1]*G,np.clip(x[2],.02,.98),F,sel)[0]/s2+((x[2]-l1)/sl)**2
    return minimize(f,(28,33,.5),method='Nelder-Mead',options=dict(xatol=.02,fatol=.02,initial_simplex=np.array([(28,33,.5),(34,33,.5),(28,39,.5),(28,33,.56)]))).x
T0_=solve(l0[0]*G0,-l0[1]*G0,l0[2])[1]
def fake(R):return ((1-l0[2])*ph(l0[0]*G0)+l0[2]*ph(-l0[1]*G0))*T0_+np.sqrt(s2/2/W)[:,None]*(R.normal(size=F0.shape)+1j*R.normal(size=F0.shape))
def job(a):
    i,prior=a;R=np.random.default_rng(i);F=F0 if i==0 else fake(R);N=len(t);o=[]
    for b in range(60):sel=np.bincount(R.integers(0,N,N),minlength=N).astype(float);o.append(fitp(G0,F,sel) if prior else fitall(G0,F,(26,36,.53),sel).x)
    o=np.array(o);j=[]
    c=fitp(G0,F) if prior else fitall(G0,F,(26,36,.53)).x
    return i,prior,*c[:2],*((np.percentile(o[:,:2],84,0)-np.percentile(o[:,:2],16,0))/2),(np.subtract(*np.percentile(o[:,:2].sum(1),[84,16])))/2
if __name__=='__main__':
    with mp.Pool(8) as po:r=np.array(po.map(job,[(i,p) for p in(0,1) for i in range(25)],chunksize=1))
    for p in(0,1):
        x=r[r[:,1]==p];a,b=x[0],x[1:];print('light share','held' if p else 'free','| real K1 %.1f K2 %.1f, drawn-again errors %.1f %.1f, sum %.1f'%(*a[2:4],*a[4:7]),'| 24 invented sets: true scatter %.1f %.1f sum %.1f, drawn-again errors %.1f %.1f sum %.1f'%(*b[:,2:4].std(0),b[:,2:4].sum(1).std(),*np.median(b[:,4:7],0)))
