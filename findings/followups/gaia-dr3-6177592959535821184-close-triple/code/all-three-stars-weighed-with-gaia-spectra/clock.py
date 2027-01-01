"""Our own sun correction for the star's place (Earth centre; the satellite adds < 1.3 s)"""
import numpy as np,glob,re
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation,get_body_barycentric
import astropy.units as u
def corr(jd,ra=237.507635,de=-56.566157):
    t=Time(jd,format='jd',scale='tdb'); r=get_body_barycentric('earth',t).xyz.to(u.AU).value; a,d=np.radians([ra,de]); n=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]); return (n@r)*499.004784/86400
