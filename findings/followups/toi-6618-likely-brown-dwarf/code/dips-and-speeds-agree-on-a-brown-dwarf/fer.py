"""Own speeds from the 12 FEROS spectra: each 40-Angstrom piece against the mean spectrum; zero point from the oxygen lines of the Earth's air; three colours; a test with planted speeds"""
import csv,sys,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
c=299792.458; R=list(csv.DictReader(open('entry/eso_velocities.csv'))); SC=SkyCoord(84.885928,-59.005736,unit='deg'); LS=EarthLocation.from_geodetic(-70.7346*u.deg,-29.2584*u.deg,2335*u.m)
dv=1.2; G=np.arange(np.log(4150),np.log(7720),dv/c); lam=np.exp(G); W=40; CH=[a for a in range(4200,6840,W) if not(5860<a+W and a<5990) and not(6270<a+W and a<6330) and not(6465<a+W and a<6590)]; TE=[a for a in range(6870,6930,20)]+[a for a in range(7595,7690,20)]
def load():
    Z=[];T=[];B=[];H=[]
    for r in R:
        h=fits.open(f"d/f/{r['file']}.fits"); d=h[1].data; y=np.interp(G,np.log(d['WAVE'].ravel()),d['FLUX'].ravel().astype(float)); s=np.interp(np.arange(len(G)),np.arange(len(G[::50]))*50,np.convolve(np.pad(y,2000,'edge'),np.ones(2001)/2001,'same')[2000:-2000][::50]); Z.append(y/s); t=Time(h[0].header['MJD-OBS']+h[0].header['EXPTIME']/172800,format='mjd',location=LS); T.append((t.tdb+t.light_travel_time(SC)).jd-2457000); B.append(SC.radial_velocity_correction(obstime=t).to(u.km/u.s).value); H.append(h[0].header['ESO DRS BARYCORR'])
    return np.array(Z),np.array(T),np.array(B),np.array(H)
def shift(y,v): return np.interp(G,G+v/c,y)   # y moved by +v
def measure(Z,v0,pieces,w,it=6):
    v=v0.copy(); n=len(Z)
    for _ in range(it):
        A=np.array([shift(z,-a) for z,a in zip(Z,v)]); V=np.zeros((n,len(pieces))); E=V.copy()
        for i in range(n):
            T=np.median(np.delete(A,i,0),0); D=np.gradient(T,G)/c
            for j,a in enumerate(pieces): k=(lam>=a)&(lam<a+w); x=np.linspace(-1,1,k.sum()); X=np.c_[T[k],T[k]*x,T[k]*x*x,-D[k]]; z,*_=np.linalg.lstsq(X,A[i][k],rcond=None); r=A[i][k]-X@z; C=np.linalg.inv(X.T@X); V[i,j]=z[3]/z[0]; E[i,j]=np.std(r)*np.sqrt(C[3,3]*2)
        q=V-np.median(V,0); sc=1.4826*np.median(np.abs(q-np.median(q,1)[:,None]),0); ww=1/(E**2+np.maximum(sc**2-np.median(E,0)**2,0)); ww[:,sc>4*np.median(sc)]=0; d=(V*ww).sum(1)/ww.sum(1); d-=d.mean(); v=v+d
        if np.abs(d).max()<.002: break
    return v,1/np.sqrt(ww.sum(1)),V-d.mean(),ww
if __name__=='__main__':
    Z,T,B,H=load(); v0=np.array([float(r['measured_km_s']) for r in R]); v0=v0-v0.mean(); s,es,V,w=measure(Z,v0,CH,W); te,et,_,_=measure(Z,B-B.mean(),TE,20); zero=(te-te.mean())-(B-B.mean()); P=np.array(CH)+W/2; lev=34.; col=[]
    for k in (P<4900,(P>=4900)&(P<5600),P>=5600): col.append((s+(V[:,k]*w[:,k]).sum(1)/w[:,k].sum(1),1/np.sqrt(w[:,k].sum(1))))
    o=csv.writer(open('fer.csv','w'),lineterminator='\n'); o.writerow('t,v,e,blue,eb,mid,em,red,er,zero,bary,header'.split(','))
    for i in range(len(T)): o.writerow(['%.5f'%T[i]]+['%.4f'%x for x in (s[i]-zero[i],es[i],col[0][0][i]-zero[i],col[0][1][i],col[1][0][i]-zero[i],col[1][1][i],col[2][0][i]-zero[i],col[2][1][i],zero[i],B[i],H[i])])
    ent=np.array([float(r['velocity_km_s']) for r in R]); d=(s-zero)-ent; print('our speeds minus the entry: scatter %.3f km/s; median own error %.3f; zero points'%(d.std(),np.median(es)),np.round(zero,3),'| true sun correction minus header',np.round(B-H,3)); ez=np.array([float(r['zero_point_shift_km_s']) for r in R]); print('zero points of the entry (sign turned)',np.round(-(ez-ez.mean()),3))
    r=np.random.default_rng(2)
    for q in range(3): p=r.normal(0,1.5,len(Z)); p-=p.mean(); s2=measure(np.array([shift(z,a) for z,a in zip(Z,p)]),v0+p+r.normal(0,.1,len(Z)),CH,W)[0]; f=np.polyfit(p,s2-s,1)[0]; print('planted speeds: part that comes back %.4f, left over %.4f km/s'%(f,np.std(s2-s-p)))
