"""QX Cassiopeiae in Gaia DR4 single spectra: two stars on one oval 6.0047-day orbit. Spectra free and smooth, either one shared shape with a light ratio (same) or one each (free). Place in the orbit, ovalness and axis free."""
import sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
import dk
dk.PER,dk.WD,dk.W0,dk.TP=6.00467,0.,0.,0.
from dk import load,chi
Y0=dk.Y0
def sh(t,h,k,dt):return dk.shape(t,h,k,dt,0.)
def fit(t,D,mode,x0,hold=(),wt=None):
    """x = KA,KB,h,k,dt,ratio; h,k = e cos w, e sin w of star A"""
    x0=np.array(x0,float);st=np.array([25,25,.07,.07,.15,.2]);fr=[i for i in range(6 if mode=='same' else 5) if i not in hold]
    def f(z):
        x=x0.copy();x[fr]=z
        if np.hypot(x[2],x[3])>.75 or x[5]<.05 or x[5]>6 or min(x[:2])<0:return 1e9
        S=sh(t,x[2],x[3],x[4]);return chi(t,D,x[0]*S,-x[1]*S,mode,x[5],wt)
    r=minimize(f,x0[fr],method='Nelder-Mead',options=dict(initial_simplex=np.array([x0[fr]]+[x0[fr]+np.eye(6)[i][fr]*st[i] for i in fr]),xatol=3e-3,fatol=.05,maxiter=450));x=x0.copy();x[fr]=r.x;return x,r.fun
def mass(K1,K2,e):M=1.03615e-7*dk.PER*(K1+K2)**3*(1-e*e)**1.5;return M*K2/(K1+K2),M*K1/(K1+K2)
def say(x):e=np.hypot(x[2],x[3]);return 'KA %.1f KB %.1f e %.3f axis %.0f shift %.3f light B/A %.2f | masses x sin^3 i %.2f %.2f'%(x[0],x[1],e,np.degrees(np.arctan2(x[3],x[2]))%360,x[4]%dk.PER,x[5],*mass(x[0],x[1],e))
if __name__=='__main__':
    t,D=load('d/qx');n=sum(len(d[0]) for d in D);print('spectra',len(t),'points',n,np.round(t,1));o=np.zeros(len(t));c0=chi(t,D,o,o,'same');print('nothing moves %.1f'%c0)
    def job(a):m,dt,K=a;x,c=fit(t,D,m,[K,K*1.2,-.1,.1,dt,.8]);return m,x,c
    with Pool(9) as p:R=p.map(job,[(m,d,K) for m in('same','free') for d in np.arange(0,6,.75) for K in(130.,190.)],1)
    for m in('same','free'):
        for q in sorted([r for r in R if r[0]==m],key=lambda r:r[2])[:6]:print(m,say(q[1]),'misfit %.1f (%.1f below no motion)'%(q[2],c0-q[2]))
