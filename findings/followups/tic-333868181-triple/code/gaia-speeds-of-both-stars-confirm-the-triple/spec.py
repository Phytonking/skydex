"""Speeds straight from Gaia's raw spectra. Each star has its own unknown spectrum. Period, eclipse date and e cos w from TESS; free: both swings, e sin w, and k = size of the slow motion of the pair's centre (0 = no third star, 1 = as eclipse times and positions predict)."""
import numpy as np,multiprocessing as mp,pandas as pd
from scipy.optimize import minimize
import nb;from sp import spectra
from speeds import G
r,X,W,dv=spectra('a');t=r.t.to_numpy();n=X.shape[1];F=np.fft.rfft(X,axis=1);kk=np.arange(F.shape[1]);h=(kk>=5)&(kk<=300);F=F[:,h];kk=kk[h]
Q=np.loadtxt('c_joint.csv',delimiter=',')
def centre(t):
    o,_,_=nb.run(Q[:3],nb.start(Q[:3],*Q[3:14]),t-Q[15],np.array([0]));return (Q[0]*o[:,11]+Q[1]*o[:,14])/(Q[0]+Q[1])*nb.AUD
ph=lambda v:np.exp(-2j*np.pi*np.outer(v/dv,kk)/n)
def solve(vA,vB,F,w,reg=.005):
    w=w[:,None];A,B=ph(vA),ph(vB);R=reg*w.sum();a=(w*abs(A)**2).sum(0)+R;d=(w*abs(B)**2).sum(0)+R;b=(w*np.conj(A)*B).sum(0);p=(w*np.conj(A)*F).sum(0);z=(w*np.conj(B)*F).sum(0);D=a*d-abs(b)**2;x=(d*p-b*z)/D;y=(a*z-np.conj(b)*p)/D;return (w*abs(F-x*A-y*B)**2).sum(),x,y
EC=.22018;C0=centre(t)
def vel(q,t=t,c=C0):g=G(t,EC,q[2]);return q[0]*g+q[3]*c,-q[1]*g+q[3]*c
def fit(F=F,w=W,sc=1.,reg=.005,k=None,c=C0,x0=(53.,49.,.13,1.)):
    f=lambda q:solve(*vel(np.r_[q[:3],q[3] if k is None else k],c=c),F,w,reg)[0]/sc
    s=np.array([[0,0,0,0],[2,0,0,0],[0,2,0,0],[0,0,.04,0],[0,0,0,.5]])+np.array(x0)
    if k is not None:s=s[:4,:3];x0=x0[:3]
    return minimize(f,s[0],method='Nelder-Mead',options=dict(xatol=.003,fatol=.03,initial_simplex=s,maxiter=600))
SC=None
def job(a):
    kind,i=a;R=np.random.default_rng(i)
    if kind=='again':return kind,fit(w=W*np.bincount(R.integers(0,len(t),len(t)),minlength=len(t)),sc=SC).x
    if kind=='plant':
        q=B;_,x,y=solve(*vel(q),F,W);f=ph(vel(q)[0])*x+ph(vel(q)[1])*y+np.sqrt(SC/2/W)[:,None]*(R.normal(size=F.shape)+1j*R.normal(size=F.shape));return kind,fit(F=f,sc=SC).x
    if kind=='wrong':c=centre(t+i*2505/16.);x=fit(sc=SC,c=c);return kind,x.fun,x.x[3]
if __name__=='__main__':
    print('spectra',len(t),'kinds',r.kind.value_counts().to_dict());s=fit();SC=s.fun/F.size*1.0;s=fit(sc=SC);B=s.x;print('KA %.2f KB %.2f e sin w %.3f k %.2f'%tuple(B))
    z=fit(sc=SC,k=0.);print('no motion of the centre: misfit worse by %.1f'%(z.fun-s.fun),z.x.round(2));o=fit(sc=SC,k=1.);print('k = 1: worse by %.1f'%(o.fun-s.fun),o.x.round(3))
    for reg in(.001,.02):print('other smoothing',reg,fit(sc=SC,reg=reg).x.round(3))
    with mp.get_context('fork').Pool(8) as p:R=p.map(job,[('again',i) for i in range(80)]+[('plant',i) for i in range(32)]+[('wrong',i) for i in range(1,16)],chunksize=1)
    np.savetxt('c_again.csv',[a[1] for a in R if a[0]=='again'],delimiter=',',fmt='%.5f')
    for kind in('again','plant'):x=np.array([a[1] for a in R if a[0]==kind]);print(kind,'mean',x.mean(0).round(3),'scatter',x.std(0).round(3))
    print('outer motion at wrong dates (1/16 steps of 2,505 d), (gain over no motion, size k):',[(round(float(z.fun-a[1]),1),round(float(a[2]),1)) for a in R if a[0]=='wrong'],'real',round(z.fun-s.fun,1))
    # visit by visit: spectra of both stars held, both speeds free
    q=B;vA,vB=vel(q);rows=[]
    for i in range(len(t)):
        o=np.arange(len(t))!=i;_,x,y=solve(vA[o],vB[o],F[o],W[o]);f=lambda v:W[i]*(abs(F[i]-x*ph([v[0]])[0]-y*ph([v[1]])[0])**2).sum()/SC
        b=min((minimize(f,(vA[i]+a,vB[i]+c),method='Nelder-Mead',options=dict(xatol=.01,fatol=.01)) for a,c in((0,0),(3,-3),(-3,3))),key=lambda m:m.fun);H=np.zeros((2,2));e=1.
        for a in range(2):
            for c in range(2):
                u=np.eye(2)*e;H[a,c]=(f(b.x+u[a]+u[c])-f(b.x+u[a]-u[c])-f(b.x-u[a]+u[c])+f(b.x-u[a]-u[c]))/4
        C=np.linalg.inv(H/2) if np.linalg.det(H)>0 else np.full((2,2),np.nan);rows.append([t[i],b.x[0],b.x[1],C[0,0]**.5,C[1,1]**.5,vA[i],vB[i],W[i]**.5,C0[i]])
    d=pd.DataFrame(rows,columns='t vA vB eA eB mA mB sn centre'.split());d['kind']=r.kind.to_numpy();print(d.round(2).to_string());d.to_csv('c_spec.csv',index=False)
    _,x,y=solve(vA,vB,F,W);L=[(abs(v[kk>=8])**2).sum()**.5 for v in(x,y)];print('line strength of star B / star A %.2f'%(L[1]/L[0]))
