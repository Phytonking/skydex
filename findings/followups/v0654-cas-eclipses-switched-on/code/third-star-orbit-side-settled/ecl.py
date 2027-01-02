"""Middle of every eclipse in TESS (own aperture light, 1.5 and 2.5 pixels). One smooth shape from all sectors, slid in time; size, level and slope free. Main and second eclipse apart."""
import numpy as np,sys
from multiprocessing import Pool
from scipy.optimize import least_squares
from lc import raw,P,T0,SS
def get(a):s,rad=a;t,f,b=raw(s,rad);return s,rad,t,f/np.percentile(f,80)
def ev(L,ph0,win=.085):
    """pieces of light around every eclipse"""
    o=[]
    for s,rad,t,f in L:
        E=np.round((t-T0)/P-ph0);h=(t-T0-(E+ph0)*P)*24;k=abs(h)<win*P*24
        for e in np.unique(E[k]):
            q=k&(E==e);dt=np.median(np.diff(t))
            if q.sum()>.75*2*win*P/dt and abs(h[q]).min()<.6:o.append((s,t[q].mean(),h[q],f[q],e))
    return o
def shape(h,p):
    """smooth dip: (1-(|h|/H)^a)^b"""
    return np.clip(1-(abs(h)/p[0])**p[1],0,1)**p[2]
def one(o,p,loss='soft_l1'):
    s,tm,h,f,e=o;u=h/10
    def r(z):
        g=1-z[1]*shape(h-z[0]/60,p);A=np.c_[g,u*g];c=np.linalg.lstsq(A,f,rcond=None)[0];return f-A@c
    return least_squares(r,[0.,.5 if p[3] else .1],loss=loss,f_scale=.004,x_scale=[5,.1])
def run(ph0,rad,L):
    O=ev([x for x in L if x[1]==rad],ph0);main=ph0==0;p=np.array([8.5,1.7,1.3])
    def tot(q):return np.concatenate([one(o,(*q,main)).fun*100 for o in O[::2]])
    b=least_squares(tot,p,bounds=([5,1,.5],[11,4,4]),diff_step=.03,max_nfev=6).x;return [(o[0],o[1],o[4],*one(o,(*b,main)).x) for o in O],b
def j(a):return a,run(*a,LL)
if __name__=='__main__':
    with Pool(5) as p:LL=p.map(get,[(s,r) for s in SS for r in(1.5,2.5)],1)
    with Pool(4) as p:R=p.map(j,[(ph,r) for ph in(0,.5) for r in(1.5,2.5)],1)
    import pickle;pickle.dump(R,open('ecl.pkl','wb'))
    for (ph,r),(o,b) in R:
        print('phase',ph,'aperture',r,'shape',b.round(2))
        for q in o:print('   sector %d time %.2f cycle %d late %+.2f min size %.3f'%q)
