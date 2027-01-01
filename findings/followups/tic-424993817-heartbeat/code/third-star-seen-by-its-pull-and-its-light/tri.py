"""Direct fit of the 35 single Gaia DR4 spectra of TYC 5927-537-1 with real template stars: A and B on the 2.13-day orbit, their centre on the 1162-day orbit (swing KO), third star C moving the other way (K3). Line strengths and a parabola for the level are solved exactly."""
import numpy as np
from sp import load,kep
from rv2 import OUT,Kpred
from scipy.optimize import minimize
from multiprocessing import Pool
C=299792.458
def broad(s,b):
    st=3.;n=max(int(b/st)+1,1)
    if b<4:return s
    v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*.4*np.sqrt(x)+.3*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):
    w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);return np.log(w[g]),broad(s[g],b)-1
O=load();t=np.array([o[0] for o in O])+936.875;D=[]
for o in O:
    w,y,e=o[4:7];m=(w>8484)&(w<8686)&np.isfinite(y)&(e>0);lw=np.log(w[m]);u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.c_[1+0*u,u,u*u]/e[m,None])[0];q=y[m]/e[m];D.append((lw,1/e[m],Q,q-Q@(Q.T@q)))
NP=sum(len(d[0]) for d in D)
def solve(V,T,full=False,sel=None):
    n=len(V);M=np.zeros((n,n));b=np.zeros(n);yy=0;per=[]
    for j in (range(len(D)) if sel is None else sel):
        lw,W,Q,q=D[j];U=np.array([np.interp(lw-v[j]/C,*a)*W for v,a in zip(V,T)]).T;U-=Q@(Q.T@U);M+=U.T@U;b+=U.T@q;yy+=q@q
        if full:per.append(((q-U@np.zeros(n)),U,q))
    a=np.linalg.solve(M+1e-9*np.eye(n),b);c=yy-b@a
    return (c,a,np.sqrt(np.diag(np.linalg.inv(M))),np.array([((q-U@a)**2).sum() for _,U,q in per])) if full else (c,a)
# x: P-2.12579 (1e-5), e cos w, e sin w, T', KA, KB, g, KO, K3, and the outer orbit's P, e, T, w
S=np.array([1,.005,.005,.01,.7,.7,.5,1.,3.,5.2,.021,4.,.135])
X0=np.array([0,.02,.26,937.8,106,106,34.,5.,10.,OUT['P'],OUT['e'],OUT['T'],OUT['w']])
def outer(x,tt):return kep(tt,x[9],min(max(x[10],0),.97),x[12],x[11],1.)
def vel(x,tt=None):
    tt=t if tt is None else tt;e=np.hypot(x[1],x[2]);w=np.arctan2(x[2],x[1]);P=2.12579+x[0]*1e-5;T=x[3]+P*(w-np.pi/2)/(2*np.pi);I=kep(tt,P,e,w,T,1.);W=outer(x,tt);c=x[6]+x[7]*W;return [c+x[4]*I,c-x[5]*I,x[6]-x[8]*W]
def prior(x):return (((x[9:]-X0[9:])/S[9:])**2).sum()
SC=.752   # listed errors are too large: chi2 per point 0.75
def go(a):
    x0,T,sel,fix=a;fr=np.array([i for i in range(13) if i not in fix])
    def f(z):
        x=x0.copy();x[fr]+=z*S[fr];return solve(vel(x)[:len(T)],T,sel=sel)[0]/SC+prior(x)
    r=minimize(f,np.zeros(len(fr)),method='BFGS',options=dict(maxiter=60,gtol=.05));x=x0.copy();x[fr]+=r.x*S[fr];return r.fun,x
if __name__=='__main__':
    print('spectra',len(D),'points',NP,'level only',sum(d[3]@d[3] for d in D))
    J=[];L=[]
    for n in('F5','F7'):
        for b in(20,35,50):
            for ko,fix in((0.,(7,8,9,10,11,12)),(5.,(8,))):
                x=X0.copy();x[7]=ko;J.append((x,[tpl(n,b)]*2,None,fix));L.append((n,b,ko>0))
    with Pool(9) as p:R=p.map(go,J,chunksize=1)
    for l,r in zip(L,R):print(l,round(r[0],1),np.round(r[1],3))
