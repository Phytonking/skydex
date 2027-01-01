"""Photons of the two XMM-Newton fast-timing observations, with our own correction to the centre of the solar system: Earth from astropy, telescope around the Earth from JPL Horizons, TT to TDB, and the bending delay of the Sun"""
import re,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
import astropy.units as u
POS={'igr':(264.07258,-44.73499),'axj':(268.56029,-27.90982)}; C=299792.458
def sc(n,jd):
    s=open(f'd/hz_{n}.txt').read(); s=s[s.index('$$SOE')+5:s.index('$$EOE')]; A=np.array([[float(x) for i,x in enumerate(l.split(',')[:5]) if i!=1] for l in s.strip().split('\n')])
    from scipy.interpolate import CubicSpline
    return CubicSpline(A[:,0],A[:,1:])(jd)
def delay(n,sec,parts=(1,1,1)):
    """seconds to add to the spacecraft time (TT seconds since MJD 50814)"""
    g=np.arange(sec[0]-30,sec[-1]+40,20.); t=Time(50814.,g/86400,format='mjd',scale='tt'); a,d=np.radians(POS[n]); v=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]); e=get_body_barycentric('earth',t).xyz.to(u.km).value.T; s=get_body_barycentric('sun',t).xyz.to(u.km).value.T; x=sc(n,t.tdb.jd); r=e+x-s
    tdb=((t.tdb.jd1-t.tt.jd1)+(t.tdb.jd2-t.tt.jd2))*86400; R=np.linalg.norm(r,axis=1); sh=-2*4.925491e-6*np.log(1+(r@v)/R); D=parts[0]*(e@v)/C+parts[1]*(x@v)/C+parts[2]*(tdb+sh); return np.interp(sec,g,D)
def load(n,lo=500,hi=5000,half=4,parts=(1,1,1),all=False):
    d=fits.open(f'd/{n}.fits')['EVENTS'].data; k=(d['FLAG']==0)&(d['PATTERN']<=4); T,x,p,pt=[np.array(d[c][k],float) for c in ('TIME','RAWX','PI','PATTERN')]; o=np.argsort(T); T,x,p,pt=T[o],x[o],p[o],pt[o]; c=np.bincount(x[(p>500)&(p<5000)].astype(int)).argmax(); t=T+delay(n,T,parts)
    if all: return t,x,p,pt,c,T
    w=(np.abs(x-c)<=half)&(p>=lo)&(p<hi); return t[w]
