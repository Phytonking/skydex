"""TIC 150247346: search 150-800 microhertz with the 200 s and 600 s data."""
import numpy as np;from ps import load;from astropy.timeseries import LombScargle
for n in('150247346','38843858'):
    L=[l for l in load(n) if l[3]*1440<12];f=np.arange(100,800,.4);P=W=0
    for s,t,y,dt in L:w=1/np.mean(np.diff(y)**2)*len(t);P=P+w*LombScargle(t,y,fit_mean=False,center_data=False).power(f*.0864,normalization='psd')*4*dt*.0864;W+=w
    P=P/W;b=P[:len(P)//50*50].reshape(-1,50).mean(1);print(n,len(L),'sectors; 20 uHz bins from 100:',np.round(b/np.median(b),3))
