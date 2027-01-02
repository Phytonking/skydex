"""SuperWASP DR1 files (NASA Exoplanet Archive) of the star and of its 90 nearest neighbours of similar brightness with many readings."""
import csv,os,sys,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
S=[r for r in csv.DictReader(open('d/wstars.csv'))];T=next(r for r in S if r['sourceid'].startswith('1SWASP J225830.28'))
S=[r for r in S if float(r['npts'])>6000 and float(r['wasp_mag'])<15.3 and float(r['wasp_mag'])>13];S.sort(key=lambda r:(float(r['ra'])-float(T['ra']))**2*.57+(float(r['dec'])-float(T['dec']))**2)
L=[T]+[r for r in S if r is not T][:90];os.makedirs('d/w',exist_ok=True)
def g(r):
    o='d/w/'+r['sourceid'].split('J')[1]+'.fits'
    if os.path.exists(o):return 1
    try:
        b=urllib.request.urlopen('https://exoplanetarchive.ipac.caltech.edu/data/ETSS/SuperWASP/FITS/DR1/%s/%s.fits'%(r['tile'],urllib.parse.quote(r['sourceid'])),timeout=80).read();open(o,'wb').write(b);return 1
    except Exception as e:return str(e)[:60]
with ThreadPoolExecutor(6) as p:R=list(p.map(g,L))
print('stars',len(L),'fetched',R.count(1),[x for x in R if x!=1][:3])
