"""Dips of the 10.87-day planet? Official light curves, inner planet's dips removed; every possible clock"""
import glob,re,numpy as np
from astropy.io import fits
P1,T1=1.91266,None; T=[];Y=[];Sx=[]
for f in sorted(glob.glob('d/s_*.fits')+[x for x in glob.glob('d/q_*_1.fits') if not glob.glob('d/s_'+x[4:8]+'.fits')]):
    d=fits.open(f)[1].data; c=next(n for n in ('PDCSAP_FLUX','DET_FLUX','KSPSAP_FLUX') if n in d.names); t=np.array(d['TIME'],float); y=np.array(d[c],float); k=np.isfinite(t*y)&(np.array(d['QUALITY'])==0); t,y=t[k],y[k]/np.median(y[k]); u,j=np.unique(np.floor(t*48),return_inverse=True); n=np.bincount(j); t=np.bincount(j,t)/n; y=np.bincount(j,y)/n
    m=np.array([np.median(y[np.abs(t-x)<.6]) for x in t]); y=(y/m-1)*1e6; q=np.abs(y)<8*1.4826*np.median(np.abs(y))+0; q|=y<0; T.append(t[q]);Y.append(y[q]);Sx.append(re.search(r'_(\d+)',f)[1]); print(f[2:],c,'points',q.sum(),'noise per 30 min %.0f ppm'%(1.4826*np.median(np.abs(y))))
t=np.concatenate(T);y=np.concatenate(Y);s=1.4826*np.median(np.abs(y))
def box(P,w,ok,step=.02):
    ph=np.arange(0,P,step); o=[]; x=t[ok]%P; z=y[ok]; i=np.argsort(x); x=np.r_[x[i],x[i]+P]; z=np.r_[z[i],z[i]]; c=np.r_[0,np.cumsum(z)]; a=np.searchsorted(x,ph); b=np.searchsorted(x,ph+w); n=b-a; dep=np.where(n>3,-(c[b]-c[a])/np.maximum(n,1),np.nan); return ph+w/2,dep,n
A=np.ones(len(t),bool); best=max(((np.nanmax(d*np.sqrt(n)/s),P,p[np.nanargmax(d*np.sqrt(n))],np.nanmax(d)) for P in np.arange(1.9122,1.9131,.00002) for p,d,n in [box(P,.09,A)])); print('inner planet: P %.5f strength %.1f depth %.0f ppm'%(best[1],best[0],best[3])); x=(t-best[2]+best[1]/2)%best[1]-best[1]/2; ok=np.abs(x)>.09
R=[]
for P in np.arange(10.84,10.911,.001): p,d,n=box(P,.17,ok); z=d*np.sqrt(n)/s; i=np.nanargmax(z); R.append((z[i],P,p[i],d[i],n[i],np.nanmax(d),np.mean(n>3)))
r=max(R); print('10.87-d search (4 h dips): strongest %.1f at P %.3f depth %.0f ppm from %d points; deepest at any clock %.0f ppm; clocks covered %.2f'%(r[0],r[1],r[3],r[4],max(a[5] for a in R),min(a[6] for a in R)))
for D in (40,60,100,200,400):
    rg=np.random.default_rng(1); c=0
    for _ in range(40): P=10.876; q=rg.random()*P; yy=y.copy(); y[np.abs((t-q+P/2)%P-P/2)<.085]-=D; p,d,n=box(P,.17,ok); z=d*np.sqrt(n)/s; i=np.nanargmax(z); c+=(z[i]>7)&(abs((p[i]-q+P/2)%P-P/2)<.1); y[:]=yy
    print('planted dip %d ppm: found above strength 7 in %d of 40'%(D,c))
