"""Gaia DR4 speeds of TIC 198487336: inner circle on the eclipse clock, plus nothing / steady drift / bend / outer orbit."""
import csv,numpy as np
from multiprocessing import Pool
from outer import kepl
R=[r for r in csv.DictReader(open('d/tic/single.csv')) if r['rv_validity_flag']=='true'];t=np.array([float(r['obs_time_rv']) for r in R])-1802.5;v=np.array([float(r['radial_velocity']) for r in R]);e=np.array([float(r['radial_velocity_error']) for r in R])
k=e<20;t,v,e=t[k],v[k],e[k];P=2.49692;T0=2559.1518
def base(t,P=P):p=2*np.pi*(t-T0)/P;return np.c_[np.ones(len(t)),np.sin(p),np.cos(p)]
def fit(A,y,n):w=1/np.hypot(e,n);z=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];r=(y-A@z)*w;return z,np.linalg.inv((A*w[:,None]).T@(A*w[:,None])).diagonal()**.5,(r**2).sum(),(r**2).sum()-2*np.log(w).sum()
def best(A,y=None):
    y=v if y is None else y;n=min(np.arange(0,30,.5),key=lambda s:fit(A,y,s)[3]);return n,fit(A,y,n)
def orb(x):a,b=kepl(2*np.pi*(t-x[2])/x[0],x[1]);c=np.cos(np.arctan2(b/np.sqrt(1-x[1]**2)*np.sqrt(1-x[1]**2),a));nu=np.arctan2(b,a);return np.c_[np.cos(nu),np.sin(nu)]
def scan(Po,y=None,n=3.):
    y=v if y is None else y;return min((fit(np.c_[base(t),orb((Po,ec,f*Po))],y,n)[2],ec,f*Po) for ec in(0.,.2,.4,.6) for f in((0,) if ec==0 else np.arange(12)/12))
if __name__=='__main__':
    B=base(t);u=(t-950)/1000
    for nm,A in(('inner only',B),('+ drift',np.c_[B,u]),('+ bend',np.c_[B,u,u**2]),('+ 3rd order',np.c_[B,u,u**2,u**3])):
        n,(z,s,c,l)=best(A);print('%-11s chi2 own errors %.0f for %d | extra scatter %.1f -2lnL %.1f'%(nm,fit(A,v,0)[2],len(v)-A.shape[1],n,l),np.round(z,2),np.round(s,2))
    Pg=1/np.arange(1/6000,1/15,1/12000)
    with Pool(9) as p:Z=p.map(scan,Pg,8)
    c=np.array([q[0] for q in Z]);o=[]
    for i in np.argsort(c):
        if all(abs(1/Pg[i]-1/Pg[j])>1/2500 for j in o):o.append(i)
        if len(o)==8:break
    print('outer orbits:',' '.join('%.0f d chi2 %.1f e%.1f;'%(Pg[i],c[i],Z[i][1]) for i in o))
