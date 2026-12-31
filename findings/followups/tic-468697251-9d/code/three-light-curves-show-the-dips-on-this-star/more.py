"""Neighbour light in the own aperture, length of the dip, clock with sector 78, next dips"""
import csv,numpy as np,dip as D,real as R,lc as L
from astropy.time import Time
from multiprocessing import Pool
def ln(a):
    src,h=a; D.DUR=h/24; o=[]
    for s in D.S:
        r=D.sector(src,s)
        if r is None: continue
        v=r[2](); k=np.isfinite(v); m=D.mad(r[1]); o+= [(x,m) for x in v[k]]
    o=np.array(o).T; e=(1/o[1]**2).sum(); return src,h,(o[0]/o[1]**2).sum()/e,e**-.5
def gr(a): D.DUR=3.1/24; return R.grid(a)
if __name__=='__main__':
    S=[(float(r['ra']),float(r['dec']),float(r['phot_rp_mean_mag'] or r['phot_g_mean_mag'])) for r in csv.DictReader(open('d/g4.csv'))]; f=[]
    for r in (2.6,):
        for ra,de,m in S:
            x=(ra-L.RA)*np.cos(np.radians(de))*3600/21; y=(de-L.DE)*3600/21; g=np.random.default_rng(1).normal(0,.75,(20000,2)); f.append((np.hypot(x,y)*21,m,10**(-.4*m)*(np.hypot(g[:,0]+x,g[:,1]+y)<r).mean()))
    f.sort(); t=f[0][2]; print('stars within 126 arcsec, RP: ',[(round(float(a)),round(b,1),round(float(c/t),3)) for a,b,c in f[:12]]); k=t/sum(c for *_,c in f); print('own aperture: share of light from the star %.2f; own depth %.0f -> %.0f+-%.0f ppm'%(k,429,429/k,65/k))
    with Pool(9) as p:
        Z=p.map(ln,[(src,h) for src in('spoc','qlp','own') for h in (1.5,2,2.5,3.1,3.7,4.5,6)],chunksize=1); G=[r for r in p.map(gr,[(src,s) for src in('spoc','qlp','own') for s in D.S],chunksize=1) if r]
    for z in Z: print('  length %.1f h %s: %.0f+-%.0f ppm, %.1f sigma'%(z[1],z[0],z[2],z[3],z[2]/z[3]))
    for src in('spoc','qlp','own'):
        g=[r[1:] for r in G if r[0]==src]; print(src,'P/2 extra dips %.0f+-%.0f'%R.stack(g,D.P,D.T0+D.P/2)[:2],'even %.0f+-%.0f odd %.0f+-%.0f'%(*R.stack(g,2*D.P,D.T0)[:2],*R.stack(g,2*D.P,D.T0+D.P)[:2]),'thirds','%.0f+-%.0f, %.0f+-%.0f'%(*R.stack(g,D.P,D.T0+D.P/3)[:2],*R.stack(g,D.P,D.T0+2*D.P/3)[:2]))
    for n in range(168,180):
        t=Time(D.T0+n*D.P+2457000,format='jd')
        if t.jd>Time('2027-01-01').jd: print('next',t.iso[:16])
