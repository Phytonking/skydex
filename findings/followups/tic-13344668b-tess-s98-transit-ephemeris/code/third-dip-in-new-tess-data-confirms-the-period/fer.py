"""Own speeds from the 26 public FEROS spectra of TIC 13344668: each 40-Angstrom piece against the mean of the other good spectra; zero point from the oxygen lines of the Earth's air; a test with planted speeds"""
import csv,sys,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
c=299792.458; R=[r for r in csv.DictReader(open('eso.csv')) if r['dp_id']!='ADP.2026-04-16T09:19:07.930']; SC=SkyCoord(78.719797,-29.729624,unit='deg'); LS=EarthLocation.from_geodetic(-70.7346*u.deg,-29.2584*u.deg,2335*u.m); SN=np.array([float(r['snr']) for r in R])
dv=1.5; G=np.arange(np.log(4750),np.log(7720),dv/c); lam=np.exp(G); W=40; CH=[a for a in range(4800,6840,W) if not(5860<a+W and a<5990) and not(6270<a+W and a<6330) and not(6465<a+W and a<6590) and not(5560<a+W and a<5590)]; TE=[a for a in range(6870,6930,20)]+[a for a in range(7595,7690,20)]
def load():
    Z=[];T=[];B=[]
    for r in R:
        h=fits.open(f"d/f/{r['dp_id']}.fits"); d=h[1].data; w=d['WAVE'].ravel(); f=d['FLUX'].ravel().astype(float); n=3; f=np.convolve(f,np.ones(n)/n,'same'); y=np.interp(G,np.log(w),f); s=np.interp(np.arange(len(G)),np.arange(len(G[::50]))*50,np.convolve(np.pad(y,2000,'edge'),np.ones(2001)/2001,'same')[2000:-2000][::50]); y=y/s; m=np.abs(y-1)>1.5; y[m]=1; Z.append(y); t=Time(h[0].header['MJD-OBS']+h[0].header['EXPTIME']/172800,format='mjd',location=LS); T.append((t.tdb+t.light_travel_time(SC)).jd-2457000); B.append(SC.radial_velocity_correction(obstime=t).to(u.km/u.s).value)
    return np.array(Z),np.array(T),np.array(B)
def shift(y,v): return np.interp(G,G+v/c,y)
def first(Z):
    """start: whole-range comparison with the best spectrum"""
    ok=np.zeros(len(G),bool)
    for a in CH: ok|=(lam>=a)&(lam<a+W)
    T=Z[np.argmax(SN)]; g=np.arange(-60,60.1,dv); o=[]
    for y in Z: cc=np.array([np.corrcoef(shift(T,v)[ok],y[ok])[0,1] for v in g]); o.append((g[cc.argmax()],cc.max(),cc.max()/np.std(cc[np.abs(g-g[cc.argmax()])>15])))
    return np.array(o)
def measure(Z,v0,pieces,w,it=8):
    v=v0.copy(); n=len(Z); gd=SN>8
    for _ in range(it):
        A=np.array([shift(z,-a) for z,a in zip(Z,v)]); V=np.zeros((n,len(pieces))); E=V.copy()
        for i in range(n):
            o=gd.copy(); o[i]=False; T=(A[o]*SN[o,None]**2).sum(0)/(SN[o]**2).sum(); D=np.gradient(T,G)/c
            for j,a in enumerate(pieces): k=(lam>=a)&(lam<a+w); x=np.linspace(-1,1,k.sum()); X=np.c_[T[k],T[k]*x,T[k]*x*x,-D[k]]; z,*_=np.linalg.lstsq(X,A[i][k],rcond=None); r=A[i][k]-X@z; C=np.linalg.inv(X.T@X); V[i,j]=z[3]/z[0]; E[i,j]=np.std(r)*np.sqrt(C[3,3]*3)
        V-=np.median(V[gd],0); d=np.zeros(n); es=d.copy()
        for i in range(n):
            m=np.median(V[i]); q=np.abs(V[i]-m)<4*np.maximum(E[i],1.4826*np.median(np.abs(V[i]-m))); ww=1/E[i][q]**2; d[i]=(V[i][q]*ww).sum()/ww.sum(); es[i]=np.sqrt(1/ww.sum())*max(1,np.sqrt(((V[i][q]-d[i])**2*ww).sum()/(q.sum()-1)))
        d=np.clip(d,-4,4); v=v+d-d[gd].mean()
        if np.abs(d[gd]-d[gd].mean()).max()<.005: break
    return v,es
if __name__=='__main__':
    Z,T,B=load(); f=first(Z); np.savez('d/fer_in.npz',T=T,B=B,f=f); s,es=measure(Z,f[:,0],CH,W); te,et=measure(Z,B-B.mean(),TE,20); print('which frame: oxygen lines at',np.round(te-te.mean()-(B-B.mean()),2))
    zero=(te-te.mean())-(B-B.mean()); zero-=np.average(zero,weights=1/et**2); o=csv.writer(open('fer.csv','w'),lineterminator='\n'); o.writerow('file,t,v,e,zero,ezero,snr,peak,first'.split(','))
    for i in range(len(T)): o.writerow([R[i]['dp_id'],'%.5f'%T[i]]+['%.3f'%x for x in (s[i]-zero[i],es[i],zero[i],et[i],SN[i],f[i,2],f[i,0])])
    r=np.random.default_rng(2)
    for q in range(2): p=r.normal(0,3,len(Z)); g=SN>8; s2=measure(np.array([shift(z,a) for z,a in zip(Z,p)]),s+p+r.normal(0,.3,len(Z)),CH,W)[0]; d=s2-s; d-=d[g].mean(); pp=p-p[g].mean(); print('planted speeds (good spectra): part that comes back %.4f, left over %.3f km/s; all others left over %.3f'%(np.polyfit(pp[g],d[g],1)[0],np.std((d-pp)[g]),np.std((d-pp)[~g])))
