"""Own speeds from the 16 HARPS spectra: no published speed is used. Start: whole spectrum against the best one; then 40-Angstrom pieces against the mean of the other good spectra, three colours; test with planted speeds"""
import csv,sys,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
c=299792.458; I=open('ids.txt').read().split(); SC=SkyCoord(223.731888,-50.391378,unit='deg'); LS=EarthLocation.from_geodetic(-70.7346*u.deg,-29.2584*u.deg,2400*u.m)
dv=.8; G=np.arange(np.log(4200),np.log(6860),dv/c); lam=np.exp(G); W=40; CH=[a for a in range(4250,6820,W) if not(5290<a+W and a<5345) and not(5860<a+W and a<5990) and not(6270<a+W and a<6330) and not(6465<a+W and a<6590)]
def load():
    Z=[];T=[];H=[];SN=[]
    for i in I:
        h=fits.open(f"d/f/{i}.fits"); d=h[1].data; w=d['WAVE'].ravel(); f=d['FLUX'].ravel().astype(float); f=np.convolve(f,np.ones(5)/5,'same'); y=np.interp(G,np.log(w),f); n=len(G); s=np.interp(np.arange(n),np.arange(len(G[::50]))*50,np.convolve(np.pad(y,2000,'edge'),np.ones(2001)/2001,'same')[2000:-2000][::50]); y=y/s; y[np.abs(y-1)>1.5]=1; Z.append(y); H.append((h[0].header.get('SPECSYS'),h[1].header.get('SPECSYS'),h[0].header['MJD-OBS'],h[0].header['EXPTIME'])); SN.append(h[0].header.get('SNR',0)); t=Time(h[0].header['MJD-OBS']+h[0].header['EXPTIME']/172800,format='mjd',location=LS); T.append((t.tdb+t.light_travel_time(SC)).jd-2457000)
    return np.array(Z),np.array(T),np.array(SN),H
def shift(y,v): return np.interp(G,G+v/c,y)
def first(Z,SN):
    ok=np.zeros(len(G),bool)
    for a in CH: ok|=(lam>=a)&(lam<a+W)
    T=Z[np.argmax(SN)]; g=np.arange(-40,40.1,dv); return np.array([g[np.argmax([np.corrcoef(shift(T,v)[ok],y[ok])[0,1] for v in g])] for y in Z])
def measure(Z,v0,SN,it=6):
    v=v0.copy(); n=len(Z); gd=SN>8; P=np.array(CH)+W/2; B=(np.ones(len(P),bool),P<4900,(P>=4900)&(P<5600),P>=5600)
    for _ in range(it):
        A=np.array([shift(z,-a) for z,a in zip(Z,v)]); V=np.zeros((n,len(CH))); E=V.copy()
        for i in range(n):
            o=gd.copy(); o[i]=False; T=(A[o]*SN[o,None]**2).sum(0)/(SN[o]**2).sum(); D=np.gradient(T,G)/c
            for j,a in enumerate(CH): k=(lam>=a)&(lam<a+W); x=np.linspace(-1,1,k.sum()); X=np.c_[T[k],T[k]*x,T[k]*x*x,-D[k]]; z=np.linalg.lstsq(X,A[i][k],rcond=None)[0]; r=A[i][k]-X@z; C=np.linalg.inv(X.T@X); V[i,j]=z[3]/z[0]; E[i,j]=np.std(r)*np.sqrt(C[3,3]*3)
        V-=np.median(V[gd],0); d=np.zeros((4,n)); es=d.copy()
        for i in range(n):
            m=np.median(V[i]); q=np.abs(V[i]-m)<4*np.maximum(E[i],1.4826*np.median(np.abs(V[i]-m)))
            for b in range(4): g=q&B[b]; ww=1/E[i][g]**2; d[b,i]=(V[i][g]*ww).sum()/ww.sum(); es[b,i]=np.sqrt(1/ww.sum())*max(1,np.sqrt(((V[i][g]-d[b,i])**2*ww).sum()/(g.sum()-1)))
        s=np.clip(d[0],-4,4); u0=v.copy(); v=v+s-s[gd].mean()
        if np.abs(s[gd]-s[gd].mean()).max()<.001: break
    return u0+d,es
if __name__=='__main__':
    Z,T,SN,H=load(); f=first(Z,SN); print('frames',set(h[:2] for h in H)); d,e=measure(Z,f,SN); w=csv.writer(open('sp.csv','w'),lineterminator='\n'); w.writerow('t,v,e,blue,eb,mid,em,red,er,snr'.split(','))
    for i in range(len(T)): w.writerow(['%.5f'%T[i]]+['%.4f'%x for b in range(4) for x in (d[b,i],e[b,i])]+['%.1f'%SN[i]])
    R=list(csv.DictReader(open('entry/harps_velocities.csv'))); en=np.array([float(r['velocity_km_s']) for r in R]); x=d[0]-en; g=SN>8; print('ours minus the entry: scatter %.1f m/s (spectra with S/N above 8), all %.1f; our median error %.1f m/s; times differ by at most %.1f s (spectrum %d)'%(x[g].std()*1e3,x.std()*1e3,np.median(e[0])*1e3,np.abs(T+2457000-np.array([float(r['bjd_tdb']) for r in R])).max()*86400,np.argmax(np.abs(T+2457000-np.array([float(r['bjd_tdb']) for r in R]))))); print('time difference, each (min):',np.round((T+2457000-np.array([float(r['bjd_tdb']) for r in R]))*1440,1))
    r=np.random.default_rng(2)
    for q in range(2): p=r.normal(0,4,len(Z)); d2=measure(np.array([shift(z,a) for z,a in zip(Z,p)]),f+p+r.normal(0,.3,len(Z)),SN)[0][0]; y=d2-d[0]; k=np.polyfit(p[g],y[g],1); print('planted speeds: part that comes back %.4f, left over %.1f m/s'%(k[0],1e3*np.std((y-np.polyval(k,p))[g])))
