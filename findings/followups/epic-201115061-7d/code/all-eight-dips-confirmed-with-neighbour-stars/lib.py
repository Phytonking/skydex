"""Own K2 light: sum of pixels, with pointing and shared changes taken from NEIGHBOUR stars, trend + pointing + dip fitted together."""
import numpy as np,os,warnings
warnings.filterwarnings('ignore')
T0,P,DUR=626.826,7.437,3.03/24            # entry: BJD 2457626.826, 7.437 d, 3.03 h
ME='201115061'; BADQ=sum(1<<b for b in (0,1,2,3,4,5,6,8,11,15,16,20))
NEAR=[l.split()[0] for l in open('near.txt').read().split('\n')[:70]]
def load(n,c):
    h=np.load(f'd/tpf/{n}_{c}.npz'); F=h['F'].astype(float); F=np.where(np.isfinite(F),F,0)
    if c==101: # early part: the background is still in; take off the median of the faintest third of the pixels in each exposure
        m=np.median(F,0); low=m<=np.percentile(m[m>0],35); F=F-np.median(F[:,low&(m>0)],1)[:,None,None]*(m>0)   # pixels that were never read out stay 0
    return dict(n=n,t=h['t'],F=F,q=h['q'],cad=h['cad'],km=float(h['km']))
def ap(s,r):
    """pixels within r of the brightest one (centre of light around it)"""
    m=np.median(s['F'],0); j,i=np.unravel_index(m.argmax(),m.shape); y,x=np.mgrid[:m.shape[0],:m.shape[1]]; w=np.maximum(m,0)*(np.hypot(y-j,x-i)<2.3); cy,cx=(w*y).sum()/w.sum(),(w*x).sum()/w.sum(); return np.hypot(y-cy,x-cx)<r
def flux(s,r): f=s['F'][:,ap(s,r)].sum(1); return f/np.median(f)
def centroid(s):
    a=ap(s,3.); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; w=s['F']*a; z=w.sum((1,2)); return (w*x).sum((1,2))/z,(w*y).sum((1,2))/z
def hump(t,knots): # cubic B-spline trend
    from scipy.interpolate import BSpline
    k=np.r_[[knots[0]]*3,knots,[knots[-1]]*3]; return BSpline.design_matrix(np.clip(t,knots[0],knots[-1]-1e-9),k,3).toarray()
def trend(t,step=1.):
    n=max(2,int(round(np.ptp(t)/step))+1); return hump(t,np.linspace(t[0],t[-1],n))
def dip(t,tc,dur=DUR,ing=.006,exp=.0204):
    """flat-bottomed dip of depth 1, smeared over the 29.4-minute exposure"""
    u=np.zeros_like(t)
    for o in np.linspace(-exp/2,exp/2,11): u+=np.clip((dur/2-abs(t+o-tc))/ing,0,1)/11
    return -u
def parts(t):  # early 101 | 582.6-589.7 | after the 15-day gap
    return [t<582.58,(t>=582.58)&(t<595),t>=595]
