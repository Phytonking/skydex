"""Tilt of the wide orbit from eclipse times and Gaia positions together. The pair's own orbit is k times the orbit of its light centre (k = 1: the third star is dark)."""
import pickle,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import astro
from astro import kep,BASE,SIG,Y as YA,orb
from lc import P as P1
AS=1.;FL=.15
def times(only=None):
    R=[r for r in pickle.load(open('times.pkl','rb')) if only is None or any(r[0].startswith(o) for o in only)];return np.array([r[1] for r in R]),np.array([r[2] for r in R]),np.array([np.hypot(r[3],FL if r[0][0]=='T' else 0) for r in R])
def rs(p,inc,k,tt,l,er,wa=1.,full=False):
    """p = P e Tp a w O; clock offset and period correction solved directly"""
    W=1/(SIG*AS);r=(YA-orb(p,inc))*W;A=BASE*W[:,None];z=np.linalg.lstsq(A,r,rcond=None)[0];ra=(r-A@z)*wa
    X,Z=kep(tt+1802.5,p[0],p[1],p[2]);d=k*p[3]/z[4]*np.sin(inc)*499.005/60*(X*np.sin(p[4])+Z*np.cos(p[4]))
    B=np.c_[np.ones(len(tt)),tt/1000]/er[:,None];q=(l-d)/er;c=np.linalg.lstsq(B,q,rcond=None)[0];rt=q-B@c
    return (ra,rt,c,d) if full else np.r_[ra,rt]
X0={}
def fit(a):
    i,sgn,k,T_,wa=a;inc=np.radians(i);o=None
    if i not in X0:X0[i]=astro.best(inc)[1]
    for dw in(0,.6,-.6):
        x=X0[i].copy();x[4]+=(np.pi if sgn<0 else 0)+dw;x[5]+=(np.pi if sgn<0 else 0)-dw
        r=least_squares(rs,x,args=(inc,k,*T_,wa),x_scale=[3,.05,20,.05,.3,.3],bounds=([300,0,2400,.01,-30,-30],[400,.9,2950,5,30,30]))
        if o is None or r.cost<o.cost:o=r
    ra,rt,c,d=rs(o.x,inc,k,*T_,wa,True);return i,sgn,k,(ra@ra),(rt@rt),o.x,c,d
GRID=(90,100,110,120,125,130,135,140,145,150,155,160,165,170,175,178)
def both(x):return min((fit((x[0],s,*x[1:])) for s in(1,-1)),key=lambda r:r[3]+r[4])
if __name__=='__main__':
    T_=times();print('times used',len(T_[0]));tt,l,er=T_;B=np.c_[np.ones(len(tt)),tt/1000]/er[:,None];q=l/er;c=np.linalg.lstsq(B,q,rcond=None)[0];print('steady clock: chi2 %.1f for %d'%(((q-B@c)**2).sum(),len(tt)-2))
    with Pool(8) as p:
        for nm,o,k in(('all times, k=1',None,1.),('all times, k=1.3',None,1.3),('TESS only, k=1',['TESS'],1.)):
            R=p.map(both,[(i,k,times(o),1.) for i in GRID],1);m=min(r[3]+r[4] for r in R);print(nm)
            for r in R:print('   tilt %2d total %.1f above best | positions %.1f times %.1f'%(r[0],r[3]+r[4]-m,r[3],r[4]),'| P %.0f e %.2f a %.3f'%(r[5][0],r[5][1],r[5][3]),'clock %+.2f min %+.2f min/1000 d'%tuple(r[6]),'swing seen in times %.2f min'%(np.ptp(r[7])),flush=True)
