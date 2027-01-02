"""Gaia's flag 128 on single detectors: does it mark bad readings, or simply any reading far from the star's usual light?"""
import csv,numpy as np
csv.field_size_limit(10**8);from gaia import main,sec
v=lambda s:np.array([float(x) if x.strip() not in('NaN','null','') else np.nan for x in s.strip('()').split(',')])
for s,n in(('5245835160846589440','TIC 845715917'),('5245835160855110016','neighbour')):
    Y=[];B=[];E=[]
    for r in csv.DictReader(open(f'd/{s}.CCD')):
        f=v(r['af_flux']);g=v(r['phot_ccd_proc_flags'])[1:10].astype(int);t=np.nanmedian(v(r['af_obs_time']))-1802.5
        if len(f)==9 and len(g)==9:Y+=list(f);B+=list(g&128>0);E+=[main(t)>.1 or sec(t)>.1]*9
    Y,B,E=map(np.array,(Y,B,E));k=np.isfinite(Y);Y,B,E=Y[k],B[k],E[k];Y=Y/np.median(Y);d=abs(Y-1)
    print(n,'readings',len(Y),'flagged',B.sum())
    for a,b in((0,.02),(.02,.03),(.03,.04),(.04,.045),(.045,.05),(.05,.06),(.06,9)):
        q=(d>=a)&(d<b)
        if q.sum():print('   off by %.1f to %.1f%%: %d readings, %d flagged'%(a*100,b*100,q.sum(),B[q].sum()))
