"""Where is the light lost? Light lost (in e/s) at the predicted times in a small mask (1.3 pixels) on the star and on its neighbours, all sectors; errors from the same sums at other clock shifts"""
import csv,re,numpy as np,dip as D,lc as L
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
N=[(L.RA,L.DE,'star')]
for r in csv.DictReader(open('d/g4.csv')):
    ra,de,g=float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag']); a=np.hypot((ra-L.RA)*np.cos(np.radians(de)),de-L.DE)*3600
    if 5<a<75 and g<18 and not any(np.hypot((ra-n[0])*np.cos(np.radians(de)),de-n[1])*3600<8 for n in N): N.append((ra,de,'%.0f arcsec, G %.1f'%(a,g)))
for a in (0,90,180,270): N.append((L.RA+45/3600*np.cos(np.radians(a+20))/np.cos(np.radians(L.DE)),L.DE+45/3600*np.sin(np.radians(a+20)),'empty place %d'%a))
SH=np.r_[0,np.arange(.4,8.9,.12)]
def go(f):
    s=int(re.search(r'tc_p_(\d+)',f)[1]); h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); t,F=t[ok],F[ok]; u,i=np.unique(np.floor(t*144).astype(int),return_inverse=True); n=np.bincount(i); ny,nx=F.shape[1:]; C=np.array([np.bincount(i,F[:,a,b]) for a in range(ny) for b in range(nx)]).T/n[:,None]; T=np.bincount(i,t)/n; z=np.load(f'd/own_{s}.npz'); C=C[np.isin(np.round(T,5),np.round(z['t'],5))]; X=np.c_[z['cx'],z['cy'],z['sky']/1e3]; w=WCS(h[2].header); yy,xx=np.mgrid[:ny,:nx]; on=np.median(C,0)>1; T=z['t']
    c=D.T0+D.P*np.arange(np.ceil((T[0]-D.T0-9)/D.P),np.floor((T[-1]-D.T0)/D.P)+1); O=np.full((len(N),len(SH),len(c)),np.nan)
    for j,(ra,de,_) in enumerate(N):
        x,y=w.all_world2pix(ra,de,0); ap=(np.hypot(xx-x,yy-y).ravel()<1.3)&on
        if ap.sum()<4: continue
        Y=C[:,ap].sum(1)-z['sky']*ap.sum(); O[j]=[[D.depth(T,Y/1e6,X,v+a) if T[0]<v+a<T[-1] else np.nan for v in c] for a in SH]
    return O/np.nanstd(O[0]),np.nanstd(O[0]),O
if __name__=='__main__':
    with Pool(9) as p: R=p.map(go,L.files,chunksize=1)
    wt=[1/r[1]**2 for r in R]
    for j,n in enumerate(N):
        v=[]
        for a in range(len(SH)): x=np.concatenate([r[2][j,a] for r in R]); w=np.concatenate([np.full(r[2].shape[2],q) for r,q in zip(R,wt)]); k=np.isfinite(x); v.append((x[k]*w[k]).sum()/w[k].sum() if k.any() else np.nan)
        v=np.array(v); print('%-24s lost light %.2f+-%.2f e/s (%.1f sigma)'%(n[2],v[0],np.nanstd(v[1:]),v[0]/np.nanstd(v[1:])))
