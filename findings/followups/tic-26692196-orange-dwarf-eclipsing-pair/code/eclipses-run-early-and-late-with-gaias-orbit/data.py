"""Brightness of TIC 26692196: ZTF g, r, i (single nights) and TESS sectors 56 and 83 (own aperture sums), all on one barycentric clock (BTJD)."""
import csv,glob,warnings,numpy as np
from sunclock import corr
warnings.filterwarnings('ignore')
RA,DE,P,T0=331.975040,26.423690,1.956854,2300.8202
def jdtdb(mjd):jd=np.asarray(mjd)+2400000.5+69.18/86400;return jd+corr(jd,RA,DE)-2457000
def ztf():
    o=[]
    R=[r for r in csv.DictReader(open('d/z/z.csv')) if int(r['catflags'])==0]
    for id_ in sorted({r['oid'] for r in R}):
        q=[r for r in R if r['oid']==id_];
        if len(q)<40:continue
        t=jdtdb([float(r['mjd'])+float(r['exptime'])/2/86400 for r in q]);m=np.array([float(r['mag']) for r in q]);e=np.array([float(r['magerr']) for r in q]);ph=(t-T0)/P%1;out=(abs((ph+.25)%.5-.25)>.04)
        # level per season
        s=np.floor((t-90)/365.25).astype(int);y=m.copy()
        for k in set(s):y[s==k]-=np.median(m[(s==k)&out]) if ((s==k)&out).sum()>7 else np.median(m[out])
        f=10**(-.4*y);o.append((q[0]['filtercode'],t,f,e*.921))
    return o
def tess():
    from astropy.io import fits
    from astropy.wcs import WCS
    o=[]
    for s in(56,83):
        h=fits.open(glob.glob(f'd/t/tic/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);g=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g];I=np.median(F,0);x,y=WCS(h[2].header).all_world2pix(RA,DE,0);yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<1.3;b=np.median(F[:,I<np.percentile(I,20)],1);f=F[:,m].sum(1)-b*m.sum();tc=t-c+corr(t-c+2457000,RA,DE);f=f/np.median(f)
        ph=(tc-T0)/P%1;out=abs((ph+.25)%.5-.25)>.035;q=np.ones(len(f));
        for i,a in enumerate(tc):
            k=out&(abs(tc-a)<.45)
            if k.sum()>30:q[i]=np.median(f[k])
        o.append(('T%d'%s,tc,f/q,np.full(len(f),1.48*np.median(abs(f/q-1)[out]))))
    return o
if __name__=='__main__':
    for n,t,f,e in ztf()+tess():
        ph=((t-T0)/P+.5)%1-.5;print(n,len(t),'%.0f-%.0f'%(t.min(),t.max()),'error %.3f'%np.median(e),'scatter out %.3f'%(1.48*np.median(abs(f-1)[abs((ph+.25)%.5-.25)>.04])),'main',' '.join('%.3f'%np.median(f[abs(ph-a)<.0035]) if (abs(ph-a)<.0035).sum() else '-' for a in np.arange(-.028,.029,.007)),'second',' '.join('%.3f'%np.median(f[abs(abs(ph)-.5)<.006]) for _ in(1,)),'points in main',(abs(ph)<.024).sum())
