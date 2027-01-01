"""Spin of the star in TESS: slow waves in the uncorrected light (simple mask, sky taken off), per sector"""
import glob,re,numpy as np
from astropy.io import fits
def ls(t,y,f): 
    o=[]
    for x in f: a=2*np.pi*x*t; X=np.c_[np.ones(len(t)),t-t.mean(),np.cos(a),np.sin(a)]; b=np.linalg.lstsq(X,y,rcond=None)[0]; o.append((((y-X@b)**2).sum(),np.hypot(b[2],b[3])))
    o=np.array(o); X=np.c_[np.ones(len(t)),t-t.mean()]; b=np.linalg.lstsq(X,y,rcond=None)[0]; return 1-o[:,0]/((y-X@b)**2).sum(),o[:,1]
def bin_(t,y,w=.125): u,j=np.unique(np.floor(t/w),return_inverse=True); n=np.bincount(j); k=n>3; return (np.bincount(j,t)/n)[k],np.array([np.median(y[j==i]) for i in range(len(u))])[k]
P=np.linspace(3,28,101)
for f in sorted(glob.glob('d/tc_q_*/*.fits'),key=lambda f:int(re.search(r'tc_q_(\d+)',f)[1])):
    s=int(re.search(r'tc_q_(\d+)',f)[1]); d=fits.open(f)[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); k=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2)); t,F=t[k],F[k]
    if len(t)<100 or np.median(F[:,5,5])<100: print('S%d not usable'%s); continue
    yy,xx=np.mgrid[:11,:11]; r=np.hypot(xx-5,yy-5); m=np.median(F,0); far=(r>4)&(m<np.percentile(m[r>4],40)); bg=np.median(F[:,far],1); y=F[:,r<2.3].sum(1)-(r<2.3).sum()*bg; y=(y/np.median(y)-1)*1e6; q=np.abs(bg-np.median(bg))<6*1.4826*np.median(np.abs(bg-np.median(bg))); T,Y=bin_(t[q],y[q]); g,a=ls(T,Y,1/P); i=g.argmax(); print('S%d raw: %d bins, scatter %.0f ppm, best wave %.1f d (explains %.2f, half-size %.0f ppm); at 10.9 d %.2f'%(s,len(T),Y.std(),P[i],g[i],a[i],g[np.abs(P-10.86).argmin()]))
for f in sorted(glob.glob('d/s_*.fits')+glob.glob('d/q_*_1.fits')):
    d=fits.open(f)[1].data; n=d.names; c='SAP_FLUX'; t=np.array(d['TIME'],float); y=np.array(d[c],float); q=np.array(d['QUALITY']); k=np.isfinite(t*y)&(q==0); T,Y=bin_(t[k],(y[k]/np.median(y[k])-1)*1e6); g,a=ls(T,Y,1/P); i=g.argmax(); print(f[2:],'%s scatter %.0f ppm, best wave %.1f d (%.2f, %.0f ppm); at 10.9 d %.2f'%(c,Y.std(),P[i],g[i],a[i],g[np.abs(P-10.86).argmin()]))
