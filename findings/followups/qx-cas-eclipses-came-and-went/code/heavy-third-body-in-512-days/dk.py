"""DK Pyxidis in Gaia DR4 single spectra: two stars on one oval orbit, each with its own free, smooth spectrum (mode 'free') or both with the same one scaled by a light ratio (mode 'same'). Star A is the one eclipsed in the 'second' eclipse of the entry, star B in the 'first'."""
import csv,glob,sys,numpy as np
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from scipy.sparse import csr_matrix
from scipy.optimize import minimize
C=299792.458;Y0=936.875;STEP=45.
LG=np.arange(np.log(8455.),np.log(8715.),STEP/C);NG=len(LG);DD=np.diff(np.eye(NG),2,axis=0);REG=DD.T@DD
TP,PER,ECC,W0,WD=1524.629033,6.178423429,.3248329,3.2598035,.01263961207
WY=W0+WD*(2457000+Y0-2459800)/365.25        # axis of star A in mid-2017 by the entry
def load(d='d/dk'):
    V={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open(d+'/single.csv'))};o=[]
    for f in glob.glob(d+'/rvs/*.csv'):
        R=[r for r in csv.DictReader(open(f)) if r['flux'] and r['flux_error']];k=R[0]['transit_id']
        if k not in V:continue
        w,y,e=[np.array([float(r[c]) for r in R]) for c in('wavelength','flux','flux_error')];w=w*10;m=(w>8480)&(w<8690)&np.isfinite(y)&(e>0);lw,y,e=np.log(w[m]),y[m],e[m];q=len(lw)//8*8;B=lambda x:x[:q].reshape(-1,8)
        iw=1/B(e)**2;s=iw.sum(1);lw=(B(lw)*iw).sum(1)/s;y=(B(y)*iw).sum(1)/s;W=s**.5;u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.c_[1+0*u,u]*W[:,None])[0];q=y*W;o.append((V[k],(lw,W,Q,q-Q@(Q.T@q))))
    o.sort(key=lambda x:x[0]);return np.array([x[0] for x in o]),[x[1] for x in o]
def shape(t,h,k,dt=0.,rate=np.degrees(WD)):
    """speed of star A for a swing of 1 (mean 0); h,k = e cos w, e sin w in mid-2017"""
    e=np.hypot(h,k);w=np.arctan2(k,h)+np.radians(rate)*(t-Y0)/365.25;wr=W0+WD*(t-2800.)/365.25;n=2*np.pi/PER-WD/365.25;L=n*(t-dt-TP)+wr;M=(L-w+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(25):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(nu+w)+e*np.cos(w)
def X1(lw,W,v):x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.clip(np.floor(x).astype(int),0,NG-2);f=np.clip(x-i,0,1);k=np.arange(len(lw));return csr_matrix((np.r_[(1-f)*W,f*W],(np.r_[k,k],np.r_[i,i+1])),shape=(len(lw),NG))
def chi(t,D,va,vb,mode='free',ratio=1.,wt=None,sm=4e2,ridge=1.,full=False):
    from scipy.sparse import hstack
    N=2*NG if mode=='free' else NG;M=np.zeros((N,N))
    for o in range(0,N,NG):M[o:o+NG,o:o+NG]=REG*sm+np.eye(NG)*ridge
    b=np.zeros(N);yy=0.
    for j,(lw,W,Q,q) in enumerate(D):
        w=1. if wt is None else wt[j]
        if w==0:continue
        A=X1(lw,W,va[j]);B=X1(lw,W,vb[j]);X=hstack([A,B]).tocsr() if mode=='free' else (A+ratio*B)/(1+ratio);U=X.T@Q;G=(X.T@X).tocoo();np.add.at(M,(G.row,G.col),w*G.data);M-=w*U@U.T;b+=w*(X.T@q);yy+=w*(q@q)
    L=cho_factor(M,overwrite_a=True,check_finite=False);z=cho_solve(L,b);c=yy-b@z;return (c,z) if full else c
def fit(t,D,mode='free',x0=None,hold=None,wt=None,d=None):
    """x = KA, KB, h, k, dt (, ratio)"""
    x0=[150.,150.,ECC*np.cos(WY),ECC*np.sin(WY),0.]+([1.] if mode=='same' else []) if x0 is None else list(x0);st=[20,20,.05,.05,.05,.15][:len(x0)]
    fr=[i for i in range(len(x0)) if hold is None or i not in hold]
    def f(z):
        x=np.array(x0,float);x[fr]=z
        if np.hypot(x[2],x[3])>.9:return 1e9
        S=shape(t,x[2],x[3],x[4]);return chi(t,D,x[0]*S,-x[1]*S,mode,x[5] if mode=='same' else 1.,wt)
    z0=np.array(x0)[fr];S=np.array([z0]+[z0+np.eye(len(fr))[i]*st[j] for i,j in enumerate(fr)]);r=minimize(f,z0,method='Nelder-Mead',options=dict(initial_simplex=S,xatol=2e-3,fatol=.05,maxiter=500));x=np.array(x0,float);x[fr]=r.x;return x,r.fun
def mass(K1,K2,e,ci=.2644854):M=1.03615e-7*PER*(K1+K2)**3*(1-e*e)**1.5/(1-ci*ci)**1.5;return M*K2/(K1+K2),M*K1/(K1+K2)
def say(x):e=np.hypot(x[2],x[3]);return 'KA %.1f KB %.1f e %.3f axis %.1f shift %+.3f d masses A %.2f B %.2f %s'%(x[0],x[1],e,np.degrees(np.arctan2(x[3],x[2]))%360,x[4],*mass(x[0],x[1],e),'light B/A %.2f'%x[5] if len(x)>5 else '')
if __name__=='__main__':
    t,D=load();n=sum(len(d[0]) for d in D);print('spectra',len(t),'points',n,'axis expected in mid-2017 %.1f'%np.degrees(WY));o=np.zeros(len(t));c0=chi(t,D,o,o,'same');print('nothing moves: %.0f'%c0)
    def job(a):
        m,h,s=a;x0=[150.,s,ECC*np.cos(WY),ECC*np.sin(WY),0.]+([1.] if m=='same' else []);x,c=fit(t,D,m,x0,h);return a,x,c
    with Pool(9) as p:
        for a,x,c in p.imap(job,[(m,h,s) for m in('free','same') for h in((2,3,4),None) for s in(150.,250.)],1):print(a,say(x),'chi2 %.1f (%.1f below no motion)'%(c,c0-c),flush=True)
