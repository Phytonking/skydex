"""One orbit for Gaia's speeds and the light of every eclipse: two limb-darkened discs on a Kepler orbit."""
import sys,numpy as np,pandas as pd,multiprocessing as mp
from scipy.optimize import least_squares
U=.65;NR=14;ed=np.linspace(0,1,NR+1);rm=(ed[1:]+ed[:-1])/2;wr=(ed[1:]**2-ed[:-1]**2)*(1-U*(1-np.sqrt(1-rm**2)));wr/=wr.sum()
def rvs(all_=False):
    r=pd.read_csv('d/EPOCH_PARAMETERS_RVS_SINGLE');r=r[r.rv_validity_flag==True];return r.obs_time_rv.to_numpy()+r.obs_time_bary_corr.to_numpy()/8.64e13-1802.5,r.radial_velocity.to_numpy(),r.radial_velocity_error.to_numpy()
def E_(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+np.sign(M)*.85*e
    for _ in range(12):f=E-e*np.sin(E)-M;E=E-f/(1-e*np.cos(E))
    return E
def nu(t,P,tp,e):E=E_(2*np.pi*(t-tp)/P,e);return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),1-e*np.cos(E)
def cover(z,r1,r2):
    """share of the light of a limb-darkened disc r1 hidden by a disc r2 at distance z"""
    a=rm*r1;z=np.maximum(z,1e-9)[:,None];c=(z*z+a*a-r2*r2)/(2*z*a);return (np.where(z+a<=r2,1.,np.where(abs(z-a)>=r2,0.,np.arccos(np.clip(c,-1,1))/np.pi))*wr).sum(1)
# q: P, tp, e cos w, e sin w, K, g, r1, r2, b=cos i, l2   (w of the star whose speed Gaia measured)
def light(q,t):
    P,tp,ec,es,K,g,r1,r2,ci,l2=q;e=np.hypot(ec,es);w=np.arctan2(es,ec);v,r=nu(t,P,tp,e);X=-r*np.cos(v+w);s=np.sin(v+w);Y=r*s*ci;z=np.hypot(X,Y);z3=r*s    # s>0: star 1 is BEHIND (farther) at v+w=90
    o=np.ones(len(t));k=z<r1+r2
    if k.any():o[k]=1-np.where(z3[k]>0,(1-l2)*cover(z[k],r1,r2),l2*cover(z[k],r2,r1))
    return o
def speed(q,t):P,tp,ec,es,K,g=q[:6];e=np.hypot(ec,es);w=np.arctan2(es,ec);v,_=nu(t,P,tp,e);return g+K*(np.cos(v+w)+e*np.cos(w))
def data():
    from lc import load
    d=load();u=((d.t-1429.)%513.25);k=(u<30)|(u>507);d=d[k].copy();d['f']=d.f
    return d.t.to_numpy(),d.f.to_numpy(),np.hypot(d.e,np.where(d.s=='G',.001,.006)).to_numpy()
T,V,S=rvs();LT,LF,LE=data();J=2.25
LO=np.array([512,905,-.99,-.99,10,0,.002,.002,-0.0,.01]);HI=np.array([514.5,945,.99,.99,150,80,.2,.2,.4,.99])
def res(q):
    if np.hypot(q[2],q[3])>.97:return np.full(len(T)+len(LT),1e3)
    return np.concatenate([(speed(q,T)-V)/np.hypot(S,J),(light(q,LT)-LF)/LE])
def rob(q):r=res(q);return np.concatenate([r[:len(T)],np.sign(r[len(T):])*np.sqrt(6.25*np.log1p((r[len(T):]/2.5)**2))])
def one(seed):
    R=np.random.default_rng(seed);e=R.uniform(.5,.93);w=R.uniform(0,2*np.pi);x=[513.3,R.uniform(916,938),e*np.cos(w),e*np.sin(w),R.uniform(25,60),33,R.uniform(.01,.05),R.uniform(.005,.03),R.uniform(0,.1),R.uniform(.1,.5)]
    try:
        # speeds and eclipse moments first
        def f0(p):
            q=np.r_[p,x[6:]]
            if np.hypot(p[2],p[3])>.96:return np.full(len(T)+2,50.)
            o=[]
            for T0 in(915.6,938.4):
                tt=np.linspace(T0-8,T0+8,161);v,r=nu(tt,p[0],p[1],np.hypot(p[2],p[3]));a=(v+np.arctan2(p[3],p[2])) ;y=r*np.cos(a);j=np.where(y[:-1]*y[1:]<0)[0];o.append(20. if len(j)==0 else min((tt[i]-y[i]*(tt[i+1]-tt[i])/(y[i+1]-y[i])-T0 for i in j),key=abs)/.2)
            return np.r_[(speed(q,T)-V)/np.hypot(S,J),o]
        a=least_squares(f0,x[:6],bounds=(LO[:6],HI[:6]),x_scale=[.1,1,.05,.05,3,2],max_nfev=60)
        x[:6]=a.x;r=least_squares(rob,np.clip(x,LO+1e-6,HI-1e-6),bounds=(LO,HI),x_scale=[.05,.5,.02,.02,2,1,.003,.003,.01,.03],max_nfev=80);return 2*r.cost,r.x
    except Exception as ex:return 1e9,np.array(x)
if __name__=='__main__':
    with mp.Pool(8) as po:R=sorted(po.map(one,range(64),chunksize=1),key=lambda a:a[0])
    print('speeds',len(T),'light readings near eclipses',len(LT))
    for c,q in R[:12]:
        r=res(q);print('%.1f speeds %.1f light(robust) %.1f |'%(c,(r[:len(T)]**2).sum(),c-(r[:len(T)]**2).sum()),'P %.3f tp %.2f e %.3f w %.1f K %.1f g %.1f r1 %.4f r2 %.4f cosi %.4f l2 %.3f'%(q[0],q[1],np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2]))%360,*q[4:]))
    np.savetxt('best.csv',[q for c,q in R[:12]],delimiter=',')
