"""TESS light curves of HD 39979 from MAST: SPOC 120 s where there is one, otherwise TESS-SPOC (200 or 600 s), otherwise QLP."""
import json,os,re,requests
from multiprocessing.pool import ThreadPool
def q(s,p):return requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps({'service':s,'params':p,'format':'json','pagesize':2000})},timeout=100).json()['data']
r=q('Mast.Caom.Filtered',{'columns':'*','filters':[{'paramName':'target_name','values':['364323133']},{'paramName':'dataproduct_type','values':['timeseries']}]});U={}
for n in('QLP','TESS-SPOC','SPOC'):
    for x in r:
        if x['provenance_name']==n and re.search('lc.fits',x['dataURL'] or ''):U[int(x['sequence_number'])]=(n,x['dataURL'])
os.makedirs('d/lc',exist_ok=True)
def g(a):
    s,(n,u)=a;f=f'd/lc/{s:03d}_{n}.fits'
    for _ in range(3):
        if not(os.path.exists(f) and os.path.getsize(f)>20000):open(f,'wb').write(requests.get('https://mast.stsci.edu/api/v0.1/Download/file?uri='+u,timeout=90).content)
        if open(f,'rb').read(6)==b'SIMPLE':return s,n
        os.remove(f)
    return s,'FAILED'
with ThreadPool(6) as p:print(sorted(p.map(g,U.items())))
