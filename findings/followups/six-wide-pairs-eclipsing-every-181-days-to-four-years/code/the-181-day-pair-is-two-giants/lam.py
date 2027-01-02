"""LAMOST spectra of the pair (resolution 7500) against two moved copies of real single giants from the same field."""
import gzip,io,sys,glob,warnings,numpy as np,pandas as pd,multiprocessing as mp
from astropy.io import fits
from scipy.optimize import least_squares
from scipy.ndimage import median_filter
warnings.filterwarnings('ignore');C=299792.458;DV=6.;R=dict(B=(4985.,5320.),R=(6340.,6790.))
def load(o):
    h=fits.open(io.BytesIO(gzip.decompress(open(f'd/lam/{o}.gz','rb').read())));S={}
    for b in 'BR':
        d=h['COADD_'+b].data[0];w,f,iv=(np.array(d[x],float) for x in('WAVELENGTH','FLUX','IVAR'));k=(f>0)&(iv>0)&np.isfinite(f);lo,hi=R[b];g=np.exp(np.arange(np.log(lo),np.log(hi),DV/C));y=np.interp(g,w[k],f[k]);e=np.interp(g,w[k],iv[k]**-.5)
        x=np.linspace(-1,1,len(g));u=np.ones(len(g),bool)
        for _ in range(8):p=np.polyfit(x[u],y[u],7);r=y/np.polyval(p,x)-1;s=1.48*np.median(abs(r[u]-np.median(r[u])));u=(r>-1.*s)&(r<3*s)
        c=np.polyval(p,x);n=y/c;n=np.where(n>1.15,1.,n);S[b]=(n,np.maximum(e/c,.004),c)
    return S
TP=pd.read_csv('d/tpl.csv');TS={o:load(o) for o in TP.obsid}
def sh(y,v):x=np.arange(len(y))*DV;return np.interp(x-v,x,y)
def fit(S,T,bands='BR',two=True,st=((-25,25),(25,-25),(-40,15),(5,10))):
    b0=None
    def res(p):
        o=[]
        for b in bands:
            y,e,_=S[b];t=T[b][0];m=(1-p[2])*sh(t,p[0])+p[2]*sh(t,p[1]) if two else sh(t,p[0]);x=np.linspace(-1,1,len(y));A=np.column_stack([m-1,np.ones(len(y)),x,x*x,x**3]);e=np.hypot(e,.01);k=slice(25,-25);c=np.linalg.lstsq(A[k]/e[k,None],y[k]/e[k],rcond=None)[0];o.append(((y-A@c)/e)[k])
        return np.concatenate(o)
    for a,b in st if two else((0,0),(-40,0),(40,0)):
        r=least_squares(res,[a,b,.5] if two else [a],loss='soft_l1',x_scale=[3,3,.05] if two else [3],bounds=([-150,-150,.02],[150,150,.98]) if two else ([-150],[150]));b0=r if b0 is None or r.cost<b0.cost else b0
    return b0
def pair(S,T,bands='BR'):
    r=fit(S,T,bands);v=r.x.copy()
    if v[1]<v[0]:v=np.array([v[1],v[0],1-v[2]])
    return v,2*r.cost,2*fit(S,T,bands,False).cost
def job(a):
    k,x=a
    if k=='star':o,t,b=x;return k,x,pair(load(o),TS[t],b)
    if k=='single':o,t=x;return k,x,pair(TS[o],TS[t])
    o1,o2,t,dv,i=x;G=np.random.default_rng(i);S={}
    for b in 'BR':
        n=load(702713072)[b][1];y=.5*sh(TS[o1][b][0],-dv/2)+.5*sh(TS[o2][b][0],dv/2+(RV[o1]-RV[o2]));S[b]=(y+G.normal(0,np.minimum(n,.3)),n,None)
    return k,x,pair(S,TS[t])
RV=dict(zip(TP.obsid,TP.rv_br0))
if __name__=='__main__':
    O=list(TP.obsid);R_=np.random.default_rng(1)
    J=[('star',(o,t,b)) for o in(702713072,715113072) for t in O for b in('BR','B','R')]+[('single',(o,t)) for o in O for t in O if o!=t][::2]+[('plant',(*R_.choice(O,2,replace=False),R_.choice(O),dv,i)) for dv in(20,35,50,65) for i in range(12)]
    with mp.Pool(8) as po:Q=po.map(job,J,chunksize=2)
    for o in(702713072,715113072):
        for b in('BR','B','R'):
            q=[(x[1],v,c,c1) for k,x,(v,c,c1) in Q if k=='star' and x[0]==o and x[2]==b];z=np.array([[v[1]-v[0],v[0]+RV[t],v[1]+RV[t],v[2],c,c1] for t,v,c,c1 in q]);i=z[:,4].argmin();print(o,b,'gap by template',z[:,0].round(1),'| median %.1f, slow %.1f fast %.1f share of the fast one %.2f | misfit two %.0f one %.0f (best template)'%(*np.median(z[:,:4],0),z[i,4],z[:,5].min()))
    z=np.array([[v[1]-v[0],min(v[2],1-v[2]),c,c1] for k,x,(v,c,c1) in Q if k=='single']);print('single giants fitted as pairs: %d, misfit ratio one/two: median %.2f max %.2f; gaps with share above .3: %s'%(len(z),np.median(z[:,3]/z[:,2]),max(z[:,3]/z[:,2]),z[z[:,1]>.3,0].round(0)))
    for dv in(20,35,50,65):z=np.array([[v[1]-v[0],v[2],c1/c] for k,x,(v,c,c1) in Q if k=='plant' and x[3]==dv]);print('planted gap %d: found %.1f +- %.1f, share %.2f +- %.2f'%(dv,z[:,0].mean(),z[:,0].std(),z[:,1].mean(),z[:,1].std()))
