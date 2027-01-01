"""Plant the fitted dip at other places of sectors 5, 98 and 107 and measure time and depth again (quick best fit, shape fixed, time and depth scale free)"""
import numpy as np
from multiprocessing import Pool
import fit3 as F
Z=np.load('d/post.npy'); m=np.median(Z,0); k,b,L,u1,u2=m[3:]
def one(a):
    s,seed=a; r=np.random.default_rng(seed+1); z=np.load(f'd/lc_{s}.npz'); ok=z['q']==0; t,y=z['t'][ok],z['mid'][ok]; sh=F.SH[s]['mid']; ex=F.EX[s]; T0=F.GUESS[s]+m[list((5,98,107)).index(s)]/1440
    real=seed<0; out=(np.abs(t-T0)>.12); c=T0 if real else r.uniform(t[0]+.4,t[-1]-.4)
    if not real and abs(c-T0)<.5: return None
    x=t-c; w=np.abs(x)<.35; 
    need=.7*86400/ex
    if (w.sum()<.85*need) or ((np.abs(x)<.085).sum()<.9*.17*86400/ex): return None
    x,y=x[w],y[w]/np.median(y[w])
    if not real: y=y*(1-sh*F.dip(x,k,b,L/24,u1,u2,ex))
    g=np.abs(x)>.085; X=np.vander(x/.35,3); best=(1e99,)
    for dt in np.arange(-40,40.1,1)/1440:
        A=np.c_[X,-F.dip(x-dt,k,b,L/24,u1,u2,ex)]; p=np.linalg.lstsq(A,y,rcond=None)[0]; c2=((y-A@p)**2).sum()
        if c2<best[0]: best=(c2,dt*1440,p[3]/np.polyval(p[:3],0)/sh)
    return s,real,best[1],best[2]
if __name__=='__main__':
    J=[(s,-1) for s in (5,98,107)]+[(s,i) for s in (5,98,107) for i in range(300)]
    with Pool(9) as p: R=[r for r in p.map(one,J,chunksize=10) if r]
    for s in (5,98,107):
        q=np.array([(r[2],r[3]) for r in R if r[0]==s and not r[1]]); a=[r for r in R if r[0]==s and r[1]][0]
        print('S%d real dip: depth %.3f of the joint depth | %d planted: time off %.1f min, scatter %.1f (68%%: %.1f), over 15 min off %d | depth %.3f, scatter %.3f'%(s,a[3],len(q),np.median(q[:,0]),q[:,0].std(),np.percentile(np.abs(q[:,0]),68),(np.abs(q[:,0])>15).sum(),np.median(q[:,1]),1.4826*np.median(np.abs(q[:,1]-np.median(q[:,1])))))
