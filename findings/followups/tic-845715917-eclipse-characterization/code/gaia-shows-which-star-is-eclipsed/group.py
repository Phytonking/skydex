"""Do the stars of the group travel together? And how often does a field star come this close in place and motion?"""
import csv,numpy as np
R=[{k:(float(v) if v else np.nan) if k not in('source_id','phot_variable_flag') else v for k,v in r.items()} for r in csv.DictReader(open('near.csv'))];A={r['source_id']:r for r in R}
e,n,c='5245835160846589440','5245835160855110016','5245835160855109888'
def sep(a,b):return np.hypot((a['ra']-b['ra'])*np.cos(np.radians(a['dec'])),a['dec']-b['dec'])*3600
for a,b in((e,n),(e,c),(n,c)):
    a,b=A[a],A[b];d=sep(a,b);dm=np.hypot(a['pmra']-b['pmra'],a['pmdec']-b['pmdec']);print(a['source_id'],b['source_id'],'apart %.2f arcsec, motion differs by %.3f mas/yr, parallax %.3f and %.3f'%(d,dm,a['parallax'],b['parallax']),' at 1600 pc: %.0f au, %.2f km/s; escape speed for 4 suns %.2f km/s'%(d*1600,dm*1.6*4.74,42.1*(4/(d*1600))**.5))
W=[{k:(float(v) if v else np.nan) if k not in('source_id','phot_variable_flag') else v for k,v in r.items()} for r in csv.DictReader(open('wide.csv'))]
W=[r for r in W if r['source_id'] not in(e,n,c)];g=A[e];N=sum(np.hypot(r['pmra']-g['pmra'],r['pmdec']-g['pmdec'])<.25 and .4<r['parallax']<.8 for r in W);M=sum(np.hypot(r['pmra']-g['pmra'],r['pmdec']-g['pmdec'])<1. for r in W);area=np.pi*1800**2
print('stars brighter than 16 within half a degree',len(W),'| with motion within 0.25 mas/yr and parallax 0.4-0.8:',N,'| motion within 1:',M,'| expected within 2.2 arcsec by chance: %.1e (from the 1 mas/yr count)'%(M*.0625*np.pi*2.2**2/area))
