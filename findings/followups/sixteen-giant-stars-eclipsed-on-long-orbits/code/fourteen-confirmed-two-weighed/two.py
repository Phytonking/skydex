"""HD 60075 (s01) and TYC 3666-1106-1 (s03): one orbit for the light (ASAS-SN, ASAS-3, Gaia) and the speeds. Star 1 is in front at the deep eclipse."""
import sys,numpy as np,pandas as pd,multiprocessing as mp
import duo;from duo import Star
from scipy.optimize import least_squares
duo.UG['A3']=.82
def load(k):
    o=[];s=pd.read_csv(f'd/{k}.asas',comment='#');s=s[(s.detected==1)&(s.flux>0)&(s.flux_err<.12*s.flux)&s.quality.isin([0,1,2,4,2048])]
    def add(t,m,b,lim):
        m=m-np.median(m);base=np.array([np.median(m[abs(t-x)<60]) for x in t]);sc=1.48*np.median(abs(m-base))
        if sc<lim:g=(m>-5*sc)&(m<.6);o.append(pd.DataFrame(dict(t=t[g],m=m[g],e=max(sc,.006),s=b)))
    for (c,b),q in s.groupby(['camera','band']):
        if len(q)>=60:q=q.sort_values('bjd');add(q.bjd.to_numpy()-2457000,-2.5*np.log10(q.flux.to_numpy()),'A'+b,.06)
    if k=='s01':
        d=[l.split() for l in open(f'd/{k}.a3') if l[:1]!='#' and l.strip()];d=np.array([(float(v[0])-7000,float(v[1+np.argmin([float(x) for x in v[6:11]])])) for v in d if v[11] in 'ABC']);d=d[d[:,1]<20];add(d[:,0],d[:,1],'A3',.08)
    p=pd.read_csv(f'd/{k}.EPOCH_PHOTOMETRY')
    for a,b in(('g','G'),('bp','B'),('rp','R')):
        f=p[a+'_flux'];t=p[a+'_obs_time']-1802.5;g=(f>0)&t.notna()&(p[a+'_flux_over_error']>20);o.append(pd.DataFrame(dict(t=t[g],m=-2.5*np.log10(f[g]/f[g].median()),e=.006,s='G'+b)))
    return pd.concat(o,ignore_index=True).sort_values('t').reset_index(drop=True)
duo.load=load
def mk(k):
    P,T=dict(s01=(531.3,1198.),s03=(221.09,1103.4))[k];s=Star(k,P,T,.008,1.)
    if k=='s01':a=np.genfromtxt('c_v_s01.csv',delimiter=',');s.T,s.V,s.S=a[:,0],a[:,1],np.full(len(a),.4)
    else:
        from sp import times,orb
        r=times(k);r=r[r.kind=='DOUBLE'];t=r.t.to_numpy();h=(r.radial_velocity_primary-r.radial_velocity_secondary).to_numpy()/2;e,w=.28,np.radians(-98.2);G=orb([221.219,1103.03,e*np.cos(w),e*np.sin(w)],t);s.T=t;s.V=np.where(G>0,abs(h),-abs(h));s.S=np.full(len(t),.45)
    return s
Z=dict(s01=[531.3,1198.,.52,-.2,21,0],s03=[221.1,1103.4,-.04,-.277,27,0])
def run(a):
    k,seed=a;s=mk(k);R=np.random.default_rng(seed);lo,hi=s.bounds();n=len(s.B);x=Z[k]+[R.uniform(.02,.12),R.uniform(.02,.12),R.uniform(0,.1),1.]+[R.uniform(.15,.6)]*n
    sc=np.array([.05,.5,.01,.01,.5,.5,.01,.01,.01,.1]+[.02]*n);r=least_squares(s.res,np.clip(x,lo+1e-6,hi-1e-6),bounds=(lo,hi),x_scale=sc,max_nfev=60,diff_step=1e-5);return 2*r.cost,r.x
if __name__=='__main__':
    for k in('s01','s03'):
        with mp.Pool(8) as po:R=sorted(po.map(run,[(k,i) for i in range(32)],chunksize=1),key=lambda a:a[0])
        s=mk(k);print(k,'speeds',len(s.T),'half-days',len(s.t),{b:len(i) for b,i in zip(s.B,s.ix)})
        for c,q in R[:6]:v=s.res(q)[:len(s.T)];print('misfit %.1f speeds %.1f | e %.4f w %.1f |'%(c,(v*v).sum(),np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2]))),' '.join('%s %.5g'%(a,b) for a,b in zip(s.names,q)),'| other eclipse %.2f'%s.conj2(q),flush=True)
        np.savetxt(f'c_{k}.csv',[np.r_[c,q] for c,q in R[:12]],delimiter=',')
