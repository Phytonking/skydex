import csv,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation,AltAz,get_body_barycentric_posvel,GeocentricTrueEcliptic
import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
AAT=EarthLocation.from_geodetic(149.0661*u.deg,-31.2770*u.deg,1164*u.m); YR=365.25
def berv(t,ra,de):
    """Earth's orbital speed towards the star, km/s"""
    v=get_body_barycentric_posvel('earth',Time(t,format='jd'))[1].xyz.to(u.km/u.s).value; n=SkyCoord(ra,de,unit='deg').cartesian.xyz.value; return n@v
def airmass(t,ra,de,loc=AAT):
    a=SkyCoord(ra,de,unit='deg').transform_to(AltAz(obstime=Time(t,format='jd'),location=loc)); z=a.alt.deg; return 1/np.sin(np.radians(z)),z
def nightly(t,v,e,c=.6):
    """c: middle of the local day, in days (0.6 Australia, 0.1 Chile)"""
    n=np.floor(t-c); o=[]
    for q in np.unique(n): k=n==q; w=1/(e[k]**2+1); o.append((np.average(t[k],weights=w),np.average(v[k],weights=w),w.sum()**-.5))
    return np.array(o).T
def aat(): return np.array([[float(x) for x in r] for r in list(csv.reader(open('entry/aat.csv')))[1:]]).T
RA,DE=84.260532,-73.699813
def wls(A,y,s):
    B=np.linalg.inv((A/s[:,None]).T@(A/s[:,None])); m=B@((A/s[:,None]).T@(y/s)); return m,B
def jit(A,y,e):
    """extra error that makes chi2 equal the free numbers"""
    lo,hi=0.,60.
    for _ in range(40):
        j=(lo+hi)/2; s=np.hypot(e,j); m,_=wls(A,y,s); lo,hi=(j,hi) if (((y-A@m)/s)**2).sum()>len(y)-A.shape[1] else (lo,j)
    return j
