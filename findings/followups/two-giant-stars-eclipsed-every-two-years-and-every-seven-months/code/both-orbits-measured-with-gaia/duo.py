"""One orbit for Gaia's speeds and all light of an eclipsed giant. Star 1 = the giant (its speeds). Every filter has its own light share of star 2 and its own slow wave with the orbit (stretched giant)."""
import sys,numpy as np,pandas as pd,multiprocessing as mp
from scipy.optimize import least_squares
from lc2 import load
NR=12;ed=np.linspace(0,1,NR+1);rm=(ed[1:]+ed[:-1])/2
UG=dict(Zg=.9,Zr=.75,Zi=.6,Ag=.88,AV=.85,GG=.7,GB=.82,GR=.62)
def wr(u):w=(ed[1:]**2-ed[:-1]**2)*(1-u*(1-np.sqrt(1-rm**2)));return w/w.sum()
def E_(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+np.sign(M)*.85*e
    for _ in range(10):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def nu(M,e):E=E_(M,e);return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),1-e*np.cos(E)
def mean(v,e):E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(v/2));return E-e*np.sin(E)
def rings(z,r1,r2):
    a=rm*r1;z=np.maximum(z,1e-9)[:,None];c=(z*z+a*a-r2*r2)/(2*z*a);return np.where(z+a<=r2,1.,np.where(abs(z-a)>=r2,0.,np.arccos(np.clip(c,-1,1))/np.pi))
class Star:
    def __init__(s,k,P0,T0,jl,jr):
        s.k=k;d=load(k);d['n']=np.floor(d.t*2);g=d.groupby(['s','n']);w=1/d.e**2;d['w']=w;d['wm']=w*d.m;d['wt']=w*d.t;a=d.groupby(['s','n'])[['w','wm','wt']].sum();med=g.m.median();b=pd.DataFrame(dict(t=a.wt/a.w,m=np.where(g.size()>2,med,a.wm/a.w),e=np.hypot(a.w**-.5,jl))).reset_index();s.b=b
        s.B=sorted(b.s.unique());s.ix=[np.where(b.s==x)[0] for x in s.B];s.t=b.t.to_numpy();s.m=b.m.to_numpy();s.e=b.e.to_numpy();s.P0=P0;s.T0=T0
        r=pd.read_csv(f'd/{k}.EPOCH_PARAMETERS_RVS_SINGLE');r=r[(r.rv_validity_flag==True)&r.radial_velocity.notna()];s.T=r.obs_time_rv.to_numpy()+r.obs_time_bary_corr.to_numpy()/8.64e13-1802.5;s.V=r.radial_velocity.to_numpy();s.S=np.hypot(r.radial_velocity_error.to_numpy(),jr)
        s.n0=9+1;s.names=['P','T','ecosw','esinw','K','g','r1','r2','cosi','dilA']+['l2_'+x for x in s.B]
    # T = middle (conjunction) of the eclipse in which star 1 stands in front
    def orb(s,q,t):
        P,T,ec,es=q[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);M0=mean((-np.pi/2-w+np.pi)%(2*np.pi)-np.pi,e);v,r=nu(2*np.pi*(t-T)/P+M0,e);return v+w,r,e,w
    def speed(s,q,t):a,r,e,w=s.orb(q,t);return q[5]+q[4]*(np.cos(a)+e*np.cos(w))
    def conj2(s,q):P,T,ec,es=q[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);f=lambda x:mean((x-w+np.pi)%(2*np.pi)-np.pi,e);return T+P*(((f(np.pi/2)-f(-np.pi/2))/2/np.pi)%1)
    def peri(s,q):P,T,ec,es=q[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);return T-P*mean((-np.pi/2-w+np.pi)%(2*np.pi)-np.pi,e)/2/np.pi
    def loss(s,q,t,band,l2):
        a,r,_,_=s.orb(q,t);r1,r2,ci=q[6:9];X=r*np.cos(a);z3=r*np.sin(a);z=np.hypot(X,z3*ci);o=np.zeros(len(t));k=z<r1+r2;b=k&(z3>0);f=k&(z3<0)
        if b.any():o[b]=(1-l2)*rings(z[b],r1,r2)@wr(UG[band])
        if f.any():o[f]=l2*rings(z[f],r2,r1)@wr(.6)
        return o*(q[9] if band[0]=='A' else 1.)
    def light(s,q,full=False):
        o=np.zeros(len(s.t));a,r,_,_=s.orb(q,s.t);H=np.column_stack([np.ones(len(a)),np.cos(2*a)/r**3,np.sin(a)/r**2,np.cos(a)]);co={}
        for j,(x,i) in enumerate(zip(s.B,s.ix)):
            m=-2.5*np.log10(1-np.minimum(s.loss(q,s.t[i],x,q[s.n0+j]),.95));y=s.m[i]-m;w=1/s.e[i];W=w.copy();A=H[i] if len(i)>40 else H[i][:,:1]
            for _ in range(2):c=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0];W=w/np.sqrt(1+((y-A@c)*w/2.5)**2)
            o[i]=m+A@c;co[x]=c
        return (o,co) if full else o
    def res(s,q):
        if np.hypot(q[2],q[3])>.93:return np.full(len(s.T)+len(s.t),30.)
        r=(s.light(q)-s.m)/s.e;v=(s.speed(q,s.T)-s.V)/s.S;f=lambda r:np.sign(r)*np.sqrt(6.25*np.log1p((r/2.5)**2));return np.concatenate([f(v),f(r)])
    def bounds(s):n=len(s.B);return np.array([s.P0-1.5,s.T0-10,-.9,-.9,1,-120,.003,.001,0,.3]+[.002]*n),np.array([s.P0+1.5,s.T0+10,.9,.9,120,120,.45,.4,.45,1.15]+[.97]*n)
def mk(k,front=True):
    if k=='cep':return Star('cep',210.61,1441.,.014,1.)
    s=Star('aql',730.2,1344.5 if front else 1624.,.012,3.);return s
def run(a):
    k,front,seed=a;s=mk(k,front);R=np.random.default_rng(seed);lo,hi=s.bounds();n=len(s.B)
    if k=='cep':x=[210.61,1441.,0,R.normal(0,.05),28.5,-62,R.uniform(.08,.18),R.uniform(.01,.06),R.uniform(0,.12),.95]+[.2]*n
    else:
        sg=1 if front else -1;x=[730.2,s.T0,sg*.19+R.normal(0,.03),sg*R.uniform(.2,.7)*(1 if R.random()<.85 else -1),R.uniform(8,25),54,R.uniform(.02,.12),R.uniform(.01,.06),R.uniform(0,.06),.95]+[.15]*n
    sc=np.array([.05,.5,.01,.03,1,1,.01,.005,.01,.1]+[.02]*n);r=least_squares(s.res,np.clip(x,lo+1e-6,hi-1e-6),bounds=(lo,hi),x_scale=sc,max_nfev=60,diff_step=1e-5);return 2*r.cost,front,r.x
if __name__=='__main__':
    W=sys.argv[1:] or ['cep','aql']
    for k,jobs in [x for x in(('cep',[('cep',True,i) for i in range(24)]),('aql',[('aql',f,i) for f in(True,False) for i in range(24)])) if x[0] in W]:
        with mp.Pool(8) as po:R=sorted(po.map(run,jobs,chunksize=1),key=lambda a:a[0])
        s=mk(k);print(k,'speeds',len(s.T),'nights',len(s.t))
        for f in(True,False):
            for c,fr,q in [r for r in R if r[1]==f][:3]:
                s=mk(k,f);v=s.res(q)[:len(s.T)];print('giant in front at the deep one:',fr,'misfit %.1f speeds %.1f |'%(c,(v*v).sum()),'e %.3f w %.0f |'%(np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2]))),' '.join('%s %.4g'%(a,b) for a,b in zip(s.names,q)),'| other eclipse %.1f'%s.conj2(q),flush=True)
        np.savetxt(f'c_{k}.csv',[np.r_[c,f,q] for c,f,q in R[:12]],delimiter=',')
