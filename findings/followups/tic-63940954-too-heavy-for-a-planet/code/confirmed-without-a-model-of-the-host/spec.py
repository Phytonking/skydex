"""Own speeds and line shapes of TIC 63940954 from the 14 public ESO spectra. The line list is made from the star's own summed spectrum; night shifts come from the oxygen lines of the Earth's air."""
import glob,csv,warnings,numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter,percentile_filter,gaussian_filter1d
from sunclock import corr
warnings.filterwarnings('ignore')
RA,DE,P,T0=36.06607,-19.96845,15.478645,2459122.61436;c=299792.458
DV=.5;X=np.arange(np.log(4400),np.log(6950),DV/c)
def bary(jd):
    from astropy.coordinates import SkyCoord,EarthLocation
    from astropy.time import Time
    import astropy.units as u
    return SkyCoord(RA*u.deg,DE*u.deg).radial_velocity_correction(obstime=Time(jd,format='jd'),location=EarthLocation.from_geodetic(-70.7345*u.deg,-29.2584*u.deg,2375*u.m)).to(u.km/u.s).value
def load(f):
    h=fits.open(f);H=h[0].header;d=h[1].data;w=np.array(d['WAVE'][0],float);y=np.array(d['FLUX' if 'FLUX' in d.names else 'FLUX_REDUCED'][0],float)
    if H.get('INSTRUME')=='FEROS' and h[1].header.get('SPECSYS','').startswith('TOPO'):print('topocentric!',f)
    mjd=H['MJD-OBS']+H['EXPTIME']/172800;jd=mjd+2400000.5+68.5/86400;F=np.interp(X,np.log(w),y)
    n=int(300/DV);s=F[::20];k=percentile_filter(gaussian_filter1d(s,2),85,size=n//4);C=np.interp(np.arange(len(F)),np.arange(0,len(F),20),gaussian_filter1d(k,n//20));return dict(f=f.split('ADP.')[1][:-5],ins=H['INSTRUME'],bjd=jd+corr(jd,RA,DE),jd=mjd+2400000.5,y=np.clip(1-F/C,-.3,1),berv=bary(mjd+2400000.5))
def tel():return (X>np.log(6868))&(X<np.log(6945))
def ccf(y,pos,wt,V):
    i0=(pos-X[0])/(DV/c);return np.array([np.sum(wt*np.interp(i0+v/DV,np.arange(len(y)),y)) for v in V])/wt.sum()
def lines(S,lo,hi,a,b):
    k=(S>np.roll(S,1))&(S>=np.roll(S,-1))&(S>lo)&(S<hi)&(X>np.log(a))&(X<np.log(b));i=np.flatnonzero(k);d=(S[i+1]-S[i-1])/(2*(2*S[i]-S[i+1]-S[i-1]));return X[i]+d*DV/c,S[i]
def peak(V,C):
    from scipy.optimize import curve_fit
    i=C.argmax();k=abs(V-V[i])<9;g=lambda v,a,m,s,b:a*np.exp(-(v-m)**2/2/s/s)+b;p,q=curve_fit(g,V[k],C[k],[C.max()-C.min(),V[i],4,C.min()]);return p
def bis(V,C,p):
    a=(C-p[3])/p[0];i=C.argmax();o=[]
    for h in np.arange(.15,.91,.05):
        l=np.interp(h,a[max(0,i-30):i+1],V[max(0,i-30):i+1]);r=np.interp(-h,-a[i:i+31],V[i:i+31]);o.append((l+r)/2)
    o=np.array(o);return o[1:5].mean()-o[9:14].mean()
if __name__=='__main__':
    D=[load(f) for f in sorted(glob.glob('d/eso/*.fits'))];E={r['file'][4:]:r for r in csv.DictReader(open('eso_velocities.csv')) if r['target']=='TIC63940954'}
    V=np.arange(-40,60.1,DV);v=np.array([float(E[d['f']]['velocity_km_s']) for d in D]);al=np.arange(len(X))
    for it in range(3):
        S=np.mean([np.interp(al+x/DV,al,d['y']) for d,x in zip(D,v)],0);pos,wt=lines(gaussian_filter1d(S,2),.12,.85,4450,6270);keep=~((np.exp(pos)>5885)&(np.exp(pos)<5905));pos,wt=pos[keep],wt[keep]
        C=[ccf(d['y'],pos,wt,V) for d in D];Q=[peak(V,x) for x in C];v=np.array([q[1] for q in Q])
    # air lines: in the frame of the telescope, compared with their mean
    t=np.array([-d['berv'] for d in D]);Vt=np.arange(-12,12.1,DV);sh=np.zeros(len(D))
    for it in range(3):
        S=np.median([np.interp(al+(x+s)/DV,al,d['y']) for d,x,s in zip(D,-t,sh)],0);pt,wa=lines(gaussian_filter1d(S,1),.1,.9,6868,6945);sh=np.array([peak(Vt,ccf(d['y'],pt+x/c,wa,Vt))[1] for d,x in zip(D,-t)]);sh-=np.median(sh)
    print(len(pos),'star lines,',len(pt),'air lines')
    O=[]
    for d,q,x,cc in zip(D,Q,sh,C):
        ph=((d['bjd']-T0)/P)%1;e=E[d['f']];O.append((d['bjd'],ph,q[1],x,q[1]-x,q[2],q[0],bis(V,cc,q),float(e['velocity_km_s']),float(e['measured_km_s']),d['ins']=='HARPS'));print('%.3f %s turn %.3f speed %.3f air %+.3f corrected %.3f width %.2f depth %.3f line slant %+.3f | finding raw %.3f corrected %.3f'%(d['bjd'],d['ins'],ph,*O[-1][2:8],O[-1][9],O[-1][8]))
    np.save('spec.npy',np.array(O,float));np.save('ccf.npy',np.array(C))
