"""Kepler light of KIC 9092496, quarters joined; list of pulsation waves by repeated subtraction with all waves refitted together."""
import glob,numpy as np,sys;from astropy.io import fits
P,T0,DUR=94.1787,2455692.52-2454833,7.4/24
def load(col='PDCSAP_FLUX',win=4.):
    T=[];F=[];Q=[]
    for f in sorted(glob.glob('d/*_llc.fits')):
        h=fits.open(f);d=h[1].data;t=np.array(d['TIME'],float);y=np.array(d[col],float);ok=np.isfinite(t)&np.isfinite(y)&((np.array(d['SAP_QUALITY'])&(1|2|4|8|16|64|128|256|32768))==0);t,y=t[ok],y[ok];q=h[0].header['QUARTER']
        g=np.r_[0,np.where(np.diff(t)>.9)[0]+1,len(t)]
        for a,b in zip(g[:-1],g[1:]):
            if b-a<100:continue
            x,z=t[a:b],y[a:b];z=z/np.median(z)
            # slow changes: splines with knots every 4 d would touch the waves; only very slow terms are taken out
            k=max(2,int((x[-1]-x[0])/win)+1);B=np.vander((x-x.mean())/(np.ptp(x)/2),min(k,9));p=np.linalg.lstsq(B,z,rcond=None)[0];r=z-B@p;s=1.48*np.median(abs(r-np.median(r)));u=abs(r)<6*s
            T.append(x[u]);F.append(r[u]*1e6);Q.append(np.full(u.sum(),q))
    return tuple(map(np.concatenate,(T,F,Q)))
def phase(t):return (t-T0+P/2)%P-P/2
def spec(t,y,f0,f1,os=6):
    """fast power spectrum (amplitude) on an even grid by binning to the Kepler cadence"""
    dt=.0204337;i=np.round((t-t[0])/dt).astype(int);n=2**int(np.ceil(np.log2(i[-1]*os)));g=np.zeros(n);np.add.at(g,i,y-y.mean());A=2*abs(np.fft.rfft(g))/len(t);f=np.fft.rfftfreq(n,dt);k=(f>f0)&(f<f1);return f[k],A[k]
def design(t,fr):x=2*np.pi*np.outer(t-t.mean(),fr);return np.hstack([np.cos(x),np.sin(x)])
def waves(t,y,N=60,f0=.15,f1=8.,snr=0,verbose=False):
    fr=[];r=y.copy()
    while len(fr)<N:
        for _ in range(min(5,N-len(fr))):       # five at a time, each refined alone, then all together
            f,A=spec(t,r,f0,f1);i=A.argmax();x=f[i]
            for w in(2e-4,4e-5,1e-5):
                g=x+np.linspace(-w,w,9);c=[np.hypot(*(np.linalg.lstsq(design(t[::3],[z]),r[::3],rcond=None)[0])) for z in g];x=g[int(np.argmax(c))]
            fr.append(x);M=design(t,[x]);r=r-M@np.linalg.lstsq(M,r,rcond=None)[0]
        # joint linear fit plus one step for the frequencies
        for _ in range(2):
            M=design(t,fr);p=np.linalg.lstsq(M,y,rcond=None)[0];n=len(fr);x=t-t.mean();D=2*np.pi*x[:,None]*(M[:,:n]*p[n:]-M[:,n:]*p[:n]);J=np.hstack([M,D]);q=np.linalg.lstsq(J,y,rcond=1e-10)[0];fr=list(np.array(fr)+np.clip(q[2*n:],-1e-4,1e-4))
        M=design(t,fr);p=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@p
        if verbose:print(len(fr),'waves left-over scatter %.0f ppm'%r.std(),flush=True)
    a=np.hypot(p[:len(fr)],p[len(fr):]);return np.array(fr),a,M@p,r
if __name__=='__main__':
    t,y,q=load();print(len(t),'points',t[0],t[-1],'scatter %.0f ppm, point to point %.0f ppm'%(y.std(),np.diff(y).std()/2**.5));m=abs(phase(t))>.75*DUR;fr,a,mod,r=waves(t[m],y[m],40,verbose=True);o=np.argsort(-a)
    for i in o[:25]:print('%.5f /d  %.0f ppm'%(fr[i],a[i]))
    np.savez('d/waves.npz',fr=fr,a=a)
