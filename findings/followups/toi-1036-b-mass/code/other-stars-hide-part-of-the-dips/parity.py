"""Are even dips really deeper than odd ones? Every dip alone, random splits, other apertures and trends, empty places, and the speeds at twice the period"""
import csv,numpy as np,fit as F
from multiprocessing import Pool
K,B,RH=.0494,.28,.60; P=3.779523
def each(S,T):
    o=[]; g2=np.array([1e-6,.02,.035,.0494,.06,.07])
    for g in S: c=np.array([F.chi([g],T,P,k,B,RH,.31,.27) for k in g2]); q=np.polyfit(g2**2,c,2); o.append((g['n'],g['s'],-q[1]/2/q[0]*1e6,1e6/np.sqrt(q[0])))
    return np.array(o)
def diff(o):
    w=1/o[:,3]**2; e=o[:,0]%2==0; a,b=[(o[k,2]*w[k]).sum()/w[k].sum() for k in (e,~e)]; return a-b,np.sqrt(1/w[e].sum()+1/w[~e].sum())
def job(a):
    ap,deg,half,f=a; T=F.T00; F.T00=T+F.P0*f
    try: return a,each(F.segs(ap,deg=deg,half=half),F.T00)
    finally: F.T00=T
if __name__=='__main__':
    J=[(ap,d,h,0.) for ap in F.L_AP for d,h in ((2,.33),(1,.22),(3,.33))]+[('small',2,.33,f) for f in np.r_[.14:.42:9j,.58:.86:9j]]
    with Pool(9) as p: O=p.map(job,J,chunksize=1)
    for a,o in O[:9]: d=diff(o); print(a[:3],'even minus odd %.0f +- %.0f ppm'%d)
    o=O[0][1]; d0=diff(o)[0]; w=1/o[:,3]**2; m=(o[:,2]*w).sum()/w.sum(); print('single dips about one depth: chi2 %.1f for %d'%(((o[:,2]-m)**2*w).sum(),len(o)-1))
    r=np.random.default_rng(1); N=20000; n=0
    for _ in range(N): q=o.copy(); q[:,0]=r.permutation(o[:,0]); n+=abs(diff(q)[0])>=abs(d0)
    print('random splits as far apart: %d of %d'%(n,N)); print('by sector:',' '.join('s%d %.0f+-%.0f'%(s,*diff(o[o[:,1]==s])) for s in np.unique(o[:,1])))
    x=np.array([diff(o)[0] for a,o in O[9:]]); print('18 empty places: even minus odd mean %.0f scatter %.0f largest %.0f'%(x.mean(),x.std(ddof=1),np.abs(x).max()))
    R=list(csv.DictReader(open('entry/v.csv'))); f=lambda k:np.array([float(r[k]) for r in R]); t,y,e=f('BJD')-2457000,f('RV_mlc_nzp'),np.hypot(f('e_RV_mlc_nzp'),2.7); u=2*np.pi*(t-3037.17287)/P
    def c(X): W=1/e; z=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0]; C=np.linalg.inv((X*W[:,None]).T@(X*W[:,None])); return (((y-X@z)*W)**2).sum(),z,np.sqrt(np.diag(C))
    one=np.ones(len(t)); A=c(np.c_[one]); B_=c(np.c_[one,np.sin(u),np.cos(u)]); D=c(np.c_[one,np.sin(u/2),np.cos(u/2)]); G=c(np.c_[one,np.sin(u),np.cos(u),np.sin(u/2),np.cos(u/2)]); H=c(np.c_[one,np.sin(u),np.cos(u),np.sin(2*u),np.cos(2*u)]); print('speeds: chi2 flat %.1f, 3.78 d %.1f, 7.56 d alone %.1f, both %.1f (swing at 7.56 d %.1f +- %.1f m/s), stretched orbit %.1f (e %.2f +- %.2f)'%(A[0],B_[0],D[0],G[0],np.hypot(*G[1][3:]),G[2][3],H[0],np.hypot(*H[1][3:])/np.hypot(*H[1][1:3]),H[2][3]/np.hypot(*H[1][1:3])))
    for M,Rs in ((.94,1.08),(1.03,1.08),(.94,1.182),(1.03,1.176)): print('star %.2f Suns heavy, %.3f wide: longest possible dip %.2f h (round orbit)'%(M,Rs,F.duration(.0494,0,M/Rs**3)))
