"""Star A of TIC 175399745: blind period searches in its Gaia DR4 speeds and, separately, in its Gaia positions; then one joint orbit."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9)
GM=4*np.pi**2;KM=4.740470
d=reduce_epochs(list(csv.DictReader(open('d/A_EPOCH_ASTROMETRY'))))
# the pair B+C lies 3.42 arcsec away at position angle 37.8+180 deg; scans where it is less than CUT arcsec off along the scan are disturbed
import os
CUT=float(os.environ.get('CUT','1.8'));SEP=3.42*np.abs(np.cos(d['psi']-np.radians(37.8)));KEEP=SEP>CUT
NA=len(d['y']);d={k:(v[KEEP] if isinstance(v,np.ndarray) and len(v)==NA else v) for k,v in d.items()}
R=list(csv.DictReader(open('d/A_EPOCH_PARAMETERS_RVS_SINGLE')))
V=np.array([(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in R if r['rv_validity_flag']=='true']).T
JV=2.;JA=0.
def nu_(t,P,e,T):
    E=kepler(2*np.pi*((t-T)/P%1),e);return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def rvlin(P,e,T,v=None,sel=slice(None)):
    t,y,s=V[:,sel];y=y if v is None else v[sel];w=1/np.hypot(s,JV);n,_,_=nu_(t,P,e,T);A=np.array([1+0*t,np.cos(n)+e,np.sin(n)]).T*w[:,None];p=np.linalg.lstsq(A,y*w,rcond=None)[0];return ((y*w-A@p)**2).sum(),p
def aslin(P,e,T,y=None,sel=slice(None)):
    S,C=np.sin(d['psi'][sel]),np.cos(d['psi'][sel]);t=d['t'][sel];w=1/np.hypot(d['s'][sel],JA);_,X,Y=nu_(t,P,e,T);A=np.array([S,C,S*t,C*t,d['f'][sel]]+([S*X,C*X,S*Y,C*Y] if P<1e5 else [])).T*w[:,None];y=(d['y'] if y is None else y)[sel]*w;p=np.linalg.lstsq(A,y,rcond=None)[0];return ((y-A@p)**2).sum(),p
EG=(0.,.2,.4,.6,.8);PH=np.linspace(0,1,12,endpoint=False)
def job(a):
    kind,fs,seed=a;rng=np.random.default_rng(seed);y=None
    if kind=='rv':f=rvlin;y=None if not seed else V[1][rng.permutation(len(V[1]))]
    else:f=aslin
    o=[]
    for q in fs:
        b=(1e99,)
        for e in EG:
            for ph in (PH if e else PH[:1]):
                c=f(1/q,e,ph/q,y)[0]
                if c<b[0]:b=(c,1/q,e,ph/q)
        o.append(b)
    return o
def joint(q,out=False,sel=(slice(None),slice(None)),light=True):
    """q: lnP, e, T, w, O, cos i, a_light (mas), K : positions and speeds share the orbit; the size of each is free"""
    lP,e,T,w,O,ci,a,K=q;P=np.exp(lP);e=min(max(e,0),.95);ci=np.clip(ci,-1,1);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    _,X,Y=nu_(d['t'],P,e,T);ra=(c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y;de=(c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y;Sg,Cg=np.sin(d['psi']),np.cos(d['psi']);o=a*(Sg*ra+Cg*de)
    W=1/np.hypot(d['s'],JA);A=np.array([Sg,Cg,Sg*d['t'],Cg*d['t'],d['f']]).T*W[:,None];y=(d['y']-o)*W;A,y=A[sel[0]],y[sel[0]];p=np.linalg.lstsq(A,y,rcond=None)[0];r1=y-A@p
    n,_,_=nu_(V[0],P,e,T);m=K*(np.cos(n+w)+e*c);ww=1/np.hypot(V[2],JV);r=(V[1]-m);g=np.sum((ww*ww*r)[sel[1]])/np.sum((ww*ww)[sel[1]]);r2=((r-g)*ww)[sel[1]]
    return (r1,r2,p,g) if out else np.r_[r1,r2]
if __name__=='__main__':
    print('positions',len(d['y']),'speeds',V.shape[1],'typical errors',np.median(d['s']),np.median(V[2]));c0=aslin(1e9,0,0)[0];print('positions without orbit chi2 %.0f, best error scale'%c0)
    F=np.arange(1/8.,1/.03,.1/5.3);ch=np.array_split(F,27)
    with Pool(9) as p:
        for kind,seeds in(('rv',range(4)),('pos',(0,))):
            for s in seeds:
                r=sorted(sum(p.map(job,[(kind,c,s) for c in ch]),[]));L=[]
                for x in r:
                    if all(abs(1/x[1]-1/y[1])>.1 for y in L):L.append(x)
                    if len(L)==6:break
                print(kind,'real' if not s else 'shuffled',' | '.join('%.1f d e%.1f chi2 %.0f'%(x[1]*365.25,x[2],x[0]) for x in L));
                if not s:np.save('A_%s.npy'%kind,np.array(L))
