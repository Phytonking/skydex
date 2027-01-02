"""All 16 stars: period and next eclipses from ground light and the Gaia dips together, eclipses drawn again for the errors."""
import numpy as np,pandas as pd,multiprocessing as mp
from astropy.time import Time
from refine import *
F=pd.read_csv('c_refine.csv')

def job(l):
    k=l[0];i=int(l[1]);r=cat[cat.gaia_dr4==i].iloc[0];d=prep(k);b=F[F.k==k].sort_values('z').iloc[-1];P0,T0,h=b.P,b['T'],b.halfw;g=dip[(dip.gaia_dr4==i)&(dip.conjunction==b.conj)];gt=g.mjd.to_numpy()-56999.5
    t=np.r_[d.t,gt];m=np.r_[d.m,g.depth_g];e=np.r_[d.e,np.full(len(gt),.01)];kk=abs(((t-T0)/P0+.5)%1-.5)*P0<h*3+3;t,m,e=t[kk],m[kk],e[kk];c=np.round((t-T0)/P0).astype(int);w=1/e**2;dp=b.depth
    sP=max(.004*P0/np.sqrt(8),.1);Ps=P0+np.linspace(-1,1,81)*min(1.5*r.orbit_error_days+.05,.012*P0);Ts=np.linspace(-1.5*h,1.5*h,31)
    # smooth-edged dip, one depth
    M=np.array([[dp*1.05/(1+np.exp((abs(t-T0-u-c*p)-h*1.15)/(.15*h+.05))) for u in Ts] for p in Ps]);Z=np.minimum(((m-M)/np.hypot(e,.25*dp))**2,12)
    R=np.random.default_rng(1);u=np.unique(c);o=[]
    for j in range(200):
        n=np.bincount(np.searchsorted(u,R.choice(u,len(u))),minlength=len(u)) if j else np.ones(len(u));S=(Z*n[np.searchsorted(u,c)]).sum(2);a=np.unravel_index(S.argmin(),S.shape);o.append((Ps[a[0]],T0+Ts[a[1]]))
    o=np.array(o);P,T=o[0];n=np.ceil((4412-T)/P);nx=o[1:,1]+n*o[1:,0];sn=(np.percentile(nx,84)-np.percentile(nx,16))/2
    G=np.r_[np.ones(len(d),bool),np.zeros(len(gt),bool)][kk];q=G&(abs(t-T-c*P)<h);D=[np.average(m[q&(c==v)],weights=w[q&(c==v)]) for v in np.unique(c[q])];nu_=len(D);de=int((np.array(D)>.4*dp).sum())  # ground light only
    return k,r['name'],r.status,r.orbit_days,r.orbit_error_days,P,(np.percentile(o[:,0],84)-np.percentile(o[:,0],16))/2,b.conj,b.depth,de,nu_,Time(T+n*P+2457000,format='jd').iso[:10],max(sn,h*.15),min(abs(P-Ps[0]),abs(P-Ps[-1]))<1e-6
if __name__=='__main__':
    with mp.Pool(6) as po:R=po.map(job,L,chunksize=1)
    f=pd.DataFrame(R,columns='k,name,status,P_gaia,eP_gaia,P,eP,conj,depth,dim,watched,next,enext,edge'.split(','));f.to_csv('c_table.csv',index=False,float_format='%.4f');print(f.round(3).to_string())
