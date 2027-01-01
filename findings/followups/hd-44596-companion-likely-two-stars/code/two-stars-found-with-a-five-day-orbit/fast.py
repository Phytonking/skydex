"""Same three-star fit as fine.py/checks.py, with sparse sums and a 15 km/s grid for the pulsating star (its lines are 88 km/s wide). All 12 numbers free."""
import numpy as np,sys
from sp import *
from second import tpl,SC,GAM
from sep import prep
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
SG=15.;G2=np.arange(np.log(8479.),np.log(8691.),SG/C);N=len(G2);d2=np.diff(np.eye(N),2,axis=0);REG=30*20*(9/SG)**3*d2.T@d2+np.eye(N)
PER=200.5
class Spec:
    def __init__(s,D,t):
        s.t=t;s.D=[];s.c=0
        for tt,lw,y,e in D:
            W=1/e;u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.column_stack([0*u+1,u,u*u])*W[:,None])[0];q=(y-1)*W;q=q-Q@(Q.T@q);s.D.append((lw,W,Q,q));s.c+=q@q
    def star(s,v):
        M=REG.copy();b=np.zeros(N);ZZ=[];s.R=[];dg=np.arange(N)
        for j,(lw,W,Q,q) in enumerate(s.D):
            x=(lw-v[j]/C-G2[0])/(G2[1]-G2[0]);i=x.astype(int);f=x-i;a,c=(1-f)*W,f*W
            M[dg,dg]+=np.bincount(i,a*a,N)+np.bincount(i+1,c*c,N);o=np.bincount(i,a*c,N)[:-1];M[dg[:-1],dg[1:]]+=o;M[dg[1:],dg[:-1]]+=o
            Z=np.array([np.bincount(i,a*Q[:,k],N)+np.bincount(i+1,c*Q[:,k],N) for k in range(3)]).T;ZZ.append(Z);b+=np.bincount(i,a*q,N)+np.bincount(i+1,c*q,N);s.R.append((i,a,c))
        ZZ=np.hstack(ZZ);M-=ZZ@ZZ.T;s.L=cho_factor(M);s.b=b;s.A=cho_solve(s.L,b);s.c0=s.c-b@s.A
    def pair(s,va,vb,Ta,Tb):
        c=np.zeros((N,2));U=np.zeros((2,2));y=np.zeros(2)
        for j,(lw,W,Q,q) in enumerate(s.D):
            u=np.column_stack([np.interp(lw-v[j]/C,*T)*W for v,T in((va,Ta),(vb,Tb))]);u-=Q@(Q.T@u);i,a,d=s.R[j]
            for k in(0,1):c[:,k]+=np.bincount(i,a*u[:,k],N)+np.bincount(i+1,d*u[:,k],N)
            U+=u.T@u;y+=u.T@q
        h=cho_solve(s.L,c);r=y-h.T@s.b;H=U-c.T@h;f=np.linalg.solve(H,r);return f,r@f
TA,TB=tpl('F9',12),tpl('G8',12)
ST=np.array([.55,np.radians(34.),-31.5,33.6,5.0653,63.9,84.,3.279,.003,.0005,26.2,-.6]);DX=np.array([.03,.1,1.5,2.,.0008,3,3,.08,.03,.03,3,2])
def speeds(p,t):
    e,w,T,K1,P,Ka,Kb,Ti,h,k,K2,g=p;W=kep(t,PER,e,w,T,1.);o=np.arctan2(k,h);x=kep(t,P,np.hypot(h,k),o,Ti+o/2/np.pi*P,1.);c=-K2*W+g+GAM;return K1*W,c+Ka*x,c-Kb*x
def chi(p,S,full=False,prior=None):
    if not(.05<p[0]<.9) or np.hypot(p[8],p[9])>.5:return 1e9
    a,b,c=speeds(p,S.t);S.star(a);f,g=S.pair(b,c,TA,TB);x=(S.c0-g)/SC
    if prior is not None:x+=sum(((p[i]-m)/s)**2 for i,(m,s) in prior.items())
    return (x,f,g/SC) if full else x
def fit(S,p0=ST,n=1100,prior=None):
    f=lambda z:chi(p0+z*DX,S,False,prior);z=np.zeros(12);b=f(z)
    for it in range(3):
        r=minimize(f,z,method='BFGS',options=dict(eps=.02,maxiter=18,gtol=.3))
        if r.fun<b:gain=b-r.fun;z,b=r.x,r.fun
        else:break
        if gain<.3:break
    p=p0+z*DX;return p,chi(p,S,True,prior)
# pulse orbit (entry's delays): shape, direction, date, swing
PR={0:(.526,.03),1:(np.radians(32.8),.05),2:(-32.8,1.5),3:(33.6,.8)}
def job(s):
    O=load();D=prep(O);t=np.array([o[0] for o in O]);kind,k=s;rng=np.random.default_rng(k);i=np.arange(len(t));
    if kind in('half','halfP'):i=i[k::2]
    if kind in('boot','bootP'):i=np.sort(rng.choice(len(t),len(t)))
    S=Spec([D[j] for j in i],t[i]);p,r=fit(S,prior=PR if kind.endswith('P') else None,n=1100 if 'boot' not in kind else 700);return kind,k,p,r
if __name__=='__main__':
    import time;O=load();D=prep(O);t=np.array([o[0] for o in O]);S=Spec(D,t);a=time.time();print('at the earlier solution',chi(ST,S,True),time.time()-a)
    from multiprocessing import Pool
    J=[('all',0),('allP',0),('half',0),('half',1),('halfP',0),('halfP',1)]+[('boot',s) for s in range(15)]+[('bootP',s) for s in range(15)];h=open('fast.csv','w');h.write('kind,seed,e,w_deg,T,K1,P,Ka,Kb,Ti,h,k,K2,g,share_a,share_b,chi2\n')
    with Pool(9) as q:
        for kind,k,p,(x,f,g) in q.imap(job,J,chunksize=1):
            p=p.copy();p[1]=np.degrees(p[1]);l=f"{kind},{k},"+','.join('%.4f'%z for z in p)+',%.4f,%.4f,%.1f'%(f[0],f[1],x);h.write(l+'\n');h.flush();print(l,flush=True)
