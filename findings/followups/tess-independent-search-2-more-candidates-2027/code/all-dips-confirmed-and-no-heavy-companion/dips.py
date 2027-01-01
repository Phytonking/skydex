"""Depth of a transit-shaped dip at every moment of every sector, in two independent ways. 'poly': 30-minute means, a curve of degree 3 in a window of 0.55 days each side; 'gp': noise with memory (Matern 3/2 + fast noise), fitted per sector with no dips masked. Errors: the scatter of the same measurement at all other moments of the sector.
RULE, written before any dip was measured in our light: at the clock of the entry, both ways must give a dip of at least 4 sigma in the combined light.
CHANGED after the first look: our first window (0.8 days, degree 4) and cuts threw out three of the five dips of star a, which lie near gaps or in light flagged for stray light (flag 2048). The window is now shorter, flag 2048 is allowed, and less is cut at the gaps. The same settings are used for both stars."""
import sys,numpy as np
from scipy.optimize import minimize
from cfg import S as CF,N
SEC=CF['sec']; T0,P=CF['T0'],CF['P']; BIN=1/48; DUR=CF['dur']
def shape(x):
    """transit of a small planet, limb-darkened, depth 1 in the middle; 0.35 h ingress"""
    h=DUR/2; u=np.clip(np.abs(x)/h,0,1); i=np.clip((h-np.abs(x))/(.35/24),0,1); mu=np.sqrt(np.maximum(1-u*u*.93,0)); return i*(1-.45*(1-mu))
def sbin(x): return np.mean([shape(x+d) for d in (-BIN/3,0,BIN/3)],0)
def light(s,ap='mid'):
    z=np.load(f'd/lc_{N}_{s}.npz'); k=((z['q']&~2048)==0)&np.isfinite(z[ap]); t,y=z['t'][k],z[ap][k]/np.median(z[ap][k]); g=np.r_[0,np.where(np.diff(t)>.3)[0]+1,len(t)]; keep=np.zeros(len(t),bool)
    for a,b in zip(g[:-1],g[1:]): keep[a:b]=(t[a:b]>t[a]+.04)&(t[a:b]<t[b-1]-.04)
    t,y=t[keep],y[keep]; j=np.floor(t/BIN).astype(int); u,i=np.unique(j,return_inverse=True); c=np.bincount(i); tt=np.bincount(i,t)/c; yy=np.bincount(i,y)/c; f=c>=.5*np.median(c); tt,yy=tt[f],yy[f]
    for _ in range(2):   # lone points far from the mean of their two neighbours
        r=np.zeros(len(yy)); r[1:-1]=yy[1:-1]-(yy[:-2]+yy[2:])/2; k=np.abs(r)<6*1.4826*np.median(np.abs(r)); tt,yy=tt[k],yy[k]
    return tt,yy*1e6-1e6
def poly(t,y,c,half=.55,deg=3):
    x=t-c; w=np.abs(x)<half; i=np.abs(x)<DUR/2
    if i.sum()<.8*DUR/BIN or min(((x<-DUR/2)&w).sum(),((x>DUR/2)&w).sum())<.6*(half-DUR/2)/BIN: return np.nan
    A=np.c_[np.vander(x[w]/half,deg+1),-sbin(x[w])]; return np.linalg.lstsq(A,y[w],rcond=None)[0][-1]
def cov(t,p): a,l,w=np.exp(p); d=np.abs(t[:,None]-t[None])*np.sqrt(3)/l; return a*a*(1+d)*np.exp(-d)+w*w*np.eye(len(t))
def gpfit(t,y):
    def nl(p):
        try: L=np.linalg.cholesky(cov(t,p)+4e6)
        except Exception: return 1e20
        z=np.linalg.solve(L,y); return .5*z@z+np.log(np.diag(L)).sum()
    k=slice(None,None,2); return minimize(lambda p:nl2(p,t[k],y[k]),[np.log(2500),np.log(.5),np.log(120)],method='Nelder-Mead',options=dict(maxiter=150,xatol=.02,fatol=.05)).x
def nl2(p,t,y):
    try: L=np.linalg.cholesky(cov(t,p)+4e6)
    except Exception: return 1e20
    z=np.linalg.solve(L,y); return .5*z@z+np.log(np.diag(L)).sum()
def gpdepth(t,y,p,cs):
    K=np.linalg.inv(cov(t,p)+4e6); M=np.array([-sbin(t-c) for c in cs]); KM=M@K; den=np.maximum((KM*M).sum(1),1e-12); o=(KM@y)/den; e=1/np.sqrt(den)
    for i,c in enumerate(cs):
        x=t-c
        if (np.abs(x)<DUR/2).sum()<.8*DUR/BIN or min(((x<-DUR/2)&(x>-.55)).sum(),((x>DUR/2)&(x<.55)).sum())<.6*(.55-DUR/2)/BIN: o[i]=np.nan
    return o,e
def scan(s,ap='mid',step=1/48.):
    t,y=light(s,ap); cs=np.arange(t[0],t[-1],step); a=np.array([poly(t,y,c) for c in cs]); p=gpfit(t,y); g,e=gpdepth(t,y,p,cs); return s,ap,cs,a,g,e,p,t,y
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(s,ap) for s in SEC for ap in ('mid','small','large')]
    with Pool(5) as p: R=p.starmap(scan,J,chunksize=1)
    import pickle; pickle.dump(R,open(f'd/scan_{N}.pkl','wb')); AP={}
    for s,ap,cs,a,g,e,p_,t,y in R:
        n=np.arange(-60,120); c=T0+n*P; c=c[(c>t[0]-.3)&(c<t[-1]+.3)]; far=np.ones(len(cs),bool)
        for x in c: far&=np.abs(cs-x)>.4
        sa,sg=[1.4826*np.nanmedian(np.abs(v[far]-np.nanmedian(v[far]))) for v in (a,g)]; 
        for x in c: i=np.argmin(np.abs(cs-x)); AP.setdefault(ap,[]).append((s,x,a[i],sa,g[i],sg)); print('S%d %-5s dip at %.3f: poly %5.0f +- %3.0f | gp %5.0f +- %3.0f (own error %.0f) | memory %.0f ppm, %.2f d, fast %.0f'%(s,ap,x,a[i],sa,g[i],sg,e[i],*np.exp(p_)))
    for ap,v in AP.items():
        v=np.array(v)
        for lab,k in (('first sectors',v[:,0]<CF['halves'][1]),('later sectors',v[:,0]>=CF['halves'][1]),('all',v[:,0]>0)):
            o=[]
            for q in (2,4): w=k&np.isfinite(v[:,q]); W=1/v[w,q+1]**2; o.append('%.0f +- %.0f ppm (%.1f sigma, %d dips, chi2 %.1f)'%((v[w,q]*W).sum()/W.sum(),W.sum()**-.5,(v[w,q]*W).sum()/W.sum()**.5,w.sum(),(((v[w,q]-(v[w,q]*W).sum()/W.sum())**2)*W).sum()) if w.any() else 'none')
            print('%-5s %-18s poly %s | gp %s'%(ap,lab,*o))
