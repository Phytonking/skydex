"""Depth in ZTF red and infrared light at the TESS clock; control: the same at 400 other phases"""
import csv,numpy as np
from astropy.time import Time
from clock import corr
from cfg import S as CF
import dips as D
for b in 'ri':
    R=[r for r in csv.DictReader(open(f'd/ztf_{b}.csv')) if int(r['catflags'])==0]; t=np.array([float(r['mjd'])+float(r['exptime'])/172800 for r in R]); jd=Time(t+2400000.5,format='jd',scale='utc').tdb.jd; t=np.array([j+corr(j,CF['ra'],CF['de']) for j in jd])-2457000
    m=np.array([float(r['mag']) for r in R]); e=np.array([float(r['magerr']) for r in R]); o=np.array([r['oid'] for r in R]); f=10**(-.4*m)
    for x in set(o): k=o==x; f[k]/=np.median(f[k])
    keep=abs(f-1)<.15; t,f,e,o=t[keep],f[keep],e[keep],o[keep]; s=1.4826*np.median(abs(f-1)); e=np.maximum(e*.921,s*.8)
    def depth(off): p=(t-CF['T0']-off+CF['P']/2)%CF['P']-CF['P']/2; h=D.shape(p); A=np.stack([(o==x)*1. for x in sorted(set(o))]+[-h],1)/e[:,None]; C=np.linalg.pinv(A.T@A); return (C@(A.T@(f/e)))[-1]*1e3,C[-1,-1]**.5*1e3,(h>.5).sum()
    d=depth(0); q=np.array([depth(x)[0] for x in np.linspace(.15,CF['P']-.15,400)]); print('ZTF',b,len(t),'points, scatter %.1f ppt; depth in the middle %.1f +- %.1f ppt (%d points inside); other phases: middle %.1f, scatter %.1f, highest %.1f'%(s*1e3,*d,np.median(q),q.std(),q.max()))
