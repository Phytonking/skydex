"""V542 Lyrae: oval orbit from Gaia DR4 single speeds. Free direction of the long axis, then held at what each published rate predicts."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
def load():
    r=[x for x in csv.DictReader(open('d/single.csv')) if x['radial_velocity']];f=lambda k:np.array([float(x[k]) for x in r]);return f('obs_time_rv')-1802.5,f('radial_velocity'),f('radial_velocity_error')
Y0=936.875
def rv(p,t,rate=0.):
    """p: period, time of mean longitude zero (-> main phase), e cos w, e sin w, K, mean; w turns at rate (deg/yr) about 2017.5"""
    P,T,h,k,K,g=p;e=np.hypot(h,k);w0=np.arctan2(k,h);w=w0+np.radians(rate)*(t-Y0)/365.25;M=2*np.pi*(t-Y0-T)/P-w;E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return g+K*(np.cos(n+w)+e*np.cos(w))
def fit(t,v,s,rate=0.,w=None,e=None,jit=2.,wt=1.,x0=None,loss='linear'):
    """w, e fixed when given"""
    S=np.hypot(s,jit)/np.sqrt(wt);best=None
    def full(q):
        if w is None:return q
        ee=q[2] if e is None else e;return np.r_[q[0],q[1],ee*np.cos(np.radians(w)),ee*np.sin(np.radians(w)),q[-2:]]
    for T in ([x0[1]] if x0 is not None else np.arange(0,2.9,.36)):
        q0=[2.91154,T,-.1,.05,60,-20] if w is None else [2.91154,T]+([.16] if e is None else [])+[60,-20]
        if x0 is not None and w is None:q0=x0
        L=[2.9110,-9]+([-.6,-.6] if w is None else [0.]*(e is None))+[20,-60];U=[2.9121,9]+([.6,.6] if w is None else [.6]*(e is None))+[100,20]
        q=least_squares(lambda q:(v-rv(full(q),t,rate))/S,q0,x_scale=[1e-4,.1]+([.05,.05] if w is None else [.05]*(e is None))+[5,5],bounds=(L,U),loss=loss)
        if best is None or q.cost<best[1]:best=(full(q.x),q.cost,q)
    r=(v-rv(best[0],t,rate))/S;return best[0],(r**2).sum(),best[2]
def ew(p):return np.hypot(p[2],p[3]),np.degrees(np.arctan2(p[3],p[2]))%360
if __name__=='__main__':
    t,v,s=load();print('speeds',len(t),'from %.1f to %.1f'%(2017.5+(t.min()-Y0)/365.25,2017.5+(t.max()-Y0)/365.25),'median error %.2f'%np.median(s))
    lo,hi=0,20
    for _ in range(18):
        j=(lo+hi)/2;p,c,_q=fit(t,v,s,1.67,jit=j);lo,hi=(j,hi) if c>len(t)-6 else (lo,j)
    print('extra scatter %.2f km/s'%j);p,c,q=fit(t,v,s,1.67,jit=j);print('P %.6f e %.3f w(2017.5) %.1f K %.1f mean %.1f chi2 %.1f'%(p[0],*ew(p),p[4],p[5],c))
    R=np.random.default_rng(1);g=np.cumsum(np.r_[0,np.diff(t)>1]);U=np.unique(g);B=[]
    for _ in range(400):
        w=np.bincount(R.integers(len(U),size=len(U)),minlength=len(U))[g];k=w>0;B.append(ew(fit(t[k],v[k],s[k],1.67,jit=j,wt=w[k],x0=p)[0])+(0,))
    B=np.array(B);print('redrawn dates (%d visits): e %.3f +- %.3f, w %.1f +- %.1f, 95%% %.1f to %.1f'%(len(U),B[:,0].mean(),B[:,0].std(),B[:,1].mean(),B[:,1].std(),*np.percentile(B[:,1],[2.5,97.5])))
    for rate in np.arange(-4,8.1,1):print('  turn inside Gaia %.1f deg/yr: chi2 %.1f'%(rate,fit(t,v,s,rate,jit=j,x0=p)[1]))
    for n,w,r in(('entry, TESS turn (177 in 2022, 1.67/yr)',177-1.67*4.5,1.67),('older rate (92.5 in 1970.5, 2.628/yr)',92.5+2.628*47,2.628),('no turn since 1970',92.5,0),('1.5/yr',92.5+1.5*47,1.5),('1.8/yr',92.5+1.8*47,1.8)):
        a=fit(t,v,s,r,w=w,jit=j);b=fit(t,v,s,r,w=w,e=.162,jit=j);print('%s: axis %.1f, chi2 %.1f (%+.1f); with e 0.162 %.1f'%(n,w%360,a[1],a[1]-c,b[1]))
    np.save('orb.npy',np.r_[p,j])
