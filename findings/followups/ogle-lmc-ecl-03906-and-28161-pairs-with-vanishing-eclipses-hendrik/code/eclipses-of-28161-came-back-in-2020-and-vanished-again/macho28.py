"""MACHO light of 28161 (star 55.3008.33, 1992-2000), never used in the fit: are the eclipses of pair 2 there, and when? Compared with what the orbit fitted to 2010-2025 says."""
import numpy as np,two,tilt as M,tilt2 as U
from multiprocessing import Pool
P1,P2=two.S['28161']['P']; a,_=two.shapes('28161'); mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def read(n):
    q=[l.split(';') for l in open(f'd/macho_{n}.txt')]; o=[]
    for r,s,im,ie in ((9,10,'r',0),(24,25,'b',0)):
        v=np.array([(float(x[4])+.5-50000,float(x[r]),float(x[s]),x[6]=='W') for x in q]); k=(v[:,1]>-90)&(v[:,2]<.1)&(v[:,2]>0); o.append(v[k])
    return o
def light(n='33',pair1=True):
    """both colours, pair 1 removed with its own size and small clock shift, in %, exposures averaged"""
    out=[]
    for v in read(n):
        t,y,e,W=v.T; y=y-np.median(y); best=None
        for d in np.arange(-.15,.1501,.005) if pair1 else [0]:
            X=np.c_[W==1,W==0,two.at(a,t,P1,d*P1)*pair1].astype(float); X=X[:,X.std(0)+X.mean(0)>0]; w=np.ones(len(t))
            for _ in range(10): c=np.linalg.lstsq(X*w[:,None],y*w,rcond=1e-9)[0]; r=y-X@c; s=mad(r); w=1/np.sqrt(1+(r/2.5/s)**2)
            h=np.log1p((r/2.5/.02)**2).sum()
            if best is None or h<best[0]: best=(h,d,c[-1],r,s)
        out.append((t,-100*(1-10**(-.4*best[3])),e*92)); print('  star',n,'points',len(t),'pair 1 size %.0f%% of OGLE at clock shift %.3f, scatter %.3f mag'%(100*best[2],best[1],best[4]))
    T=np.unique(np.round(np.concatenate([o[0] for o in out]),4)); R=np.zeros(len(T)); S=np.zeros(len(T))
    for t,r,e in out: i=np.searchsorted(T,np.round(t,4)); w=1/(mad(r)**2+e**2*0); np.add.at(R,i,r*w); np.add.at(S,i,w)
    return T,R/S,np.sqrt(1/S)
def V(p,c,h=.034): return np.clip(1-np.abs((p-c+.5)%1-.5)/h,0,None)
def dip(t,r,s,c):
    p=((t-6000)/P2)%1; v=V(p,c); X=np.c_[np.ones(len(t)),-v]; w=np.ones(len(t))
    for _ in range(10): q=np.linalg.lstsq(X*w[:,None],r*w,rcond=None)[0]; z=r-X@q; w=1/(1+(z/s/3)**2)
    return q[1],np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))[1,1]**.5*s,(v>.3).sum()
def score(q,t,r,s):
    """fall in misfit when the predicted light is put in, no free size; offset free"""
    x=(t-8000)/365.25; g=[]
    for m in (np.zeros(len(t)),M.model(q,x)):
        z=r-m; w=np.ones(len(t))
        for _ in range(8): o=(z*w).sum()/w.sum(); w=1/(1+((z-o)/s/3)**2)
        g.append(9*np.log1p(((z-o)/s/3)**2).sum())
    return g[0]-g[1]
if __name__=='__main__':
    t,r,e=light(); s=mad(r); yr=1995.8+t/365.25; print('exposures',len(t),'years %.1f-%.1f'%(yr.min(),yr.max()),'scatter %.1f%%'%s)
    q=np.load('d/best.npy'); B=np.load('d/boot.npy'); print("orbit fitted to 2010-2025, run backwards:"); x=np.arange(-20,-3,.01); k=np.abs(M.cosi(q,x))<q[2]+q[3]; j=np.flatnonzero(np.diff(k.astype(int))); print('  changes at',[(round(float(U.yr(x[i])),1),'start' if not k[i] else 'end') for i in j])
    for lo,hi in ((1992,1994),(1994,1996),(1996,1998),(1998,2000.2),(1992,1996),(1996,2000.2)):
        k=(yr>=lo)&(yr<hi); C=np.arange(0,1,.005); D=np.array([dip(t[k],r[k],s,c) for c in C]); D[D[:,2]<4,0]=0; z=D[:,0]/D[:,1]; o=[]
        for i in np.argsort(-z):
            if all(abs((C[i]-c+.5)%1-.5)>.05 for c in [v[0] for v in o]): o.append((C[i],*D[i]))
            if len(o)==4: break
        print('%.0f-%.1f n %d deepest dips anywhere:'%(lo,hi,k.sum()),' | '.join('phase %.3f %.1f+-%.1f%% (%d)'%tuple(v) for v in o))
    print('fit as it stands: gain %.1f'%score(q,t,r,s)); print('redrawn fits: gain median %.1f, 5-95%% %.1f to %.1f'%((lambda v:(np.median(v),*np.percentile(v,[5,95])))([score(b,t,r,s) for b in B])))
