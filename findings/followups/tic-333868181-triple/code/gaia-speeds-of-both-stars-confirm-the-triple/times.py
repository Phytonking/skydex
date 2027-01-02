"""Own eclipse times from the official 2-minute TESS light: mirror test (a dip is laid on its own mirror image), compared with the finding's list."""
import numpy as np,pandas as pd,glob
from astropy.io import fits
L=pd.read_csv('entry/eclipses.csv');T=[];Y=[]
for f in sorted(glob.glob('d/s0*.fits')):
    d=fits.open(f)[1].data;y=d['PDCSAP_FLUX'];g=np.isfinite(y)&(d['QUALITY']==0)&np.isfinite(d['TIME']);T.append(d['TIME'][g].astype(float));Y.append(y[g]/np.median(y[g]))
T=np.concatenate(T);Y=np.concatenate(Y);o=[]
for _,e in L.iterrows():
    t0=e.t_mid_btjd;k=abs(T-t0)<.14
    if k.sum()<190:continue
    t,y=T[k]-t0,Y[k]
    w=abs(t)>.075;p=np.polyfit(t[w],y[w],1);y=y/np.polyval(p,t);s=np.std(np.diff(y[w]))/2**.5
    c=np.arange(-.006,.00601,.0002);h=np.arange(.004,.07,.0005);f=lambda x:np.sum((np.interp(x+h,t,y)-np.interp(x-h,t,y))**2);v=np.array([f(x) for x in c]);i=np.clip(v.argmin(),4,len(c)-5);q=np.polyfit(c[i-4:i+5],v[i-4:i+5],2);o.append([t0,int(e.secondary),-q[1]/2/q[0]*86400,e.t_err_d*86400])
o=np.array(o)
for s,n in((0,'primary'),(1,'secondary')):x=o[o[:,1]==s,2];print('%s eclipses measured again: %d, ours minus the finding: mean %.1f s, scatter %.1f s, largest %.1f s (their error, median %.0f s)'%(n,len(x),x.mean(),x.std(),abs(x).max(),np.median(o[o[:,1]==s,3])))
