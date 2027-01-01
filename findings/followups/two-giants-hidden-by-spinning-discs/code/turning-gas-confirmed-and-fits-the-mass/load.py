"""Gaia DR4 single-visit spectra and light of both stars; days are BJD-2457000"""
import csv,glob,numpy as np
ID=dict(A='5350828522636862976',B='5593826360487373696'); C=299792.458; W=np.arange(8470.,8695.,.25); LG=np.log(W)
def spec(s):
    I={r['transit_id']:r for r in csv.DictReader(open(f'd/{s}_rv.csv'))}; o=[]
    for f in sorted(glob.glob(f'd/sp_{s}/*.csv')):
        R=list(csv.DictReader(open(f))); tr=R[0]['transit_id']; a=np.array([[float(r[c] or 'nan') for c in ('wavelength','flux','flux_error')] for r in R]); k=np.isfinite(a).all(1)&(a[:,2]>0); a=a[k]
        if len(a)<500 or tr not in I: continue
        y=np.interp(W,a[:,0]*10,a[:,1]); e=np.interp(W,a[:,0]*10,a[:,2]); o.append((float(I[tr]['obs_time_rv'])-1802.5,y/np.percentile(y,80),e/np.percentile(y,80)))
    o.sort(key=lambda v:v[0]); return np.array([v[0] for v in o]),np.array([v[1] for v in o]),np.array([v[2] for v in o])
def phot(s,b='g'):
    t=[];f=[]
    for r in csv.DictReader(open(f'd/{s}_ph.csv')):
        try: a,c=float(r[b+'_obs_time'])-1802.5,float(r[b+'_flux'])
        except ValueError: continue
        if np.isfinite([a,c]).all() and c>0: t.append(a); f.append(c)
    t,f=np.array(t),np.array(f); k=np.argsort(t); return t[k],f[k]
