"""Check of the TESS clocks: take off the archive's sun correction and make our own for the star's place (Earth centre; the satellite adds < 1.3 s)"""
import numpy as np,glob,re
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation,get_body_barycentric
import astropy.units as u
def corr(jd,ra=237.507635,de=-56.566157):
    t=Time(jd,format='jd',scale='tdb'); r=get_body_barycentric('earth',t).xyz.to(u.AU).value; a,d=np.radians([ra,de]); n=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]); return (n@r)*499.004784/86400
if __name__=='__main__':
    for f in sorted(glob.glob('d/tc_c_*/*.fits')):
        h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); c=np.array(d['TIMECORR'],float); k=np.isfinite(t)&(np.array(d['QUALITY'])==0); t,c=t[k],c[k]; m=corr(t-c+2457000); x=(m-c)*1440; print(re.search(r'tc_c_(\d+)',f)[1],'archive correction %.2f to %.2f min, ours minus archive: start %.2f middle %.2f end %.2f min'%(c[0]*1440,c[-1]*1440,x[0],x[len(x)//2],x[-1]),'| exposure step %.1f s'%(np.median(np.diff(t))*86400),{q:h[0].header.get(q) or h[1].header.get(q) for q in ('CAMERA','CCD','RA_OBJ','DEC_OBJ','TIMEREF','TASSIGN')})
