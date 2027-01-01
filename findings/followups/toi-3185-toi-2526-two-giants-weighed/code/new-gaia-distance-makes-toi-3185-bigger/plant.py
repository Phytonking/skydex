"""Is our speed method fair? Move every spectrum by a known speed, run the whole method again, and compare"""
import numpy as np,own as W,csv
from multiprocessing import Pool
from cfg import S as NS
c=W.c; G=W.G
def run(Z):
    n=len(Z); sh=np.zeros(n); x=np.arange(len(G)); sm=lambda y:np.interp(x,np.arange(len(G[::50]))*50,np.convolve(y[::50],np.ones(41)/41,'same'))
    lev=np.median([sm(z) for z in Z[::3]],0)
    for it in range(2):
        m=np.median([(lambda y:y/np.maximum(sm(y),1e-6))(np.interp(G,G-sh[i]/c,Z[i])) for i in range(n)],0); T=m*lev; W.F,W.TT,W.DT=Z,T,np.gradient(T,G)/c
        M=np.array([W.meas(i) for i in range(n)]); v,e=M[:,:,0],M[:,:,1]; v=v-np.median(v,0); sc=np.array([1.4826*np.median(np.abs(v[:,j]-np.median(v,1))) for j in range(v.shape[1])]); w=1/(e**2+np.maximum(sc**2-np.median(e,0)**2,0)); w[:,sc>4*np.median(sc)]=0; sh=np.average(v,axis=1,weights=w)
    lm=np.array([a+20 for a,_ in W.CH]); return sh,[np.average(v[:,k],axis=1,weights=w[:,k]) for k in (lm<4900,(lm>=4900)&(lm<5500),lm>=5500)]
def job(s):
    Z=np.load(f'd/F{NS}.npy').astype(float); d=np.zeros(len(Z))
    if s: d=np.random.default_rng(s).normal(0,60,len(Z)); Z=np.array([np.interp(G,G+d_/c,z) for d_,z in zip(d,Z)])
    return d,run(Z)
if __name__=='__main__':
    with Pool(5) as p: O=p.map(job,range(5),chunksize=1)
    b=O[0][1]
    for n,i in (('all',None),('blue',0),('middle',1),('red',2)):
        f=lambda r:r[0] if i is None else r[1][i]; k=[np.polyfit(d,f(r)-f(b),1)[0] for d,r in O[1:]]; print(NS,n,'part of a planted speed that comes back: %.3f +- %.3f'%(np.mean(k),np.std(k,ddof=1)),'left over %.1f m/s'%np.mean([np.std(f(r)-f(b)-np.polyval(np.polyfit(d,f(r)-f(b),1),d)) for d,r in O[1:]]))
