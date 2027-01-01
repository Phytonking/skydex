"""observation dates of the Euclid frames that cover a position (IRSA ObsCore)"""
import urllib.parse,urllib.request,csv,io,json,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
def q(s):
    for k in range(3):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(QUERY=s,FORMAT='CSV')),timeout=120).read().decode())))
        except Exception as e: err=e
    print('ERR',err); return []
def dates(ra,dec):
    o=[]
    for c in('euclid_DpdNirCalibratedFrame','euclid_DpdVisCalibratedQuadFrame','euclid_dr1_DpdNirStackedFrame','euclid_dr1_DpdVisStackedFrame'):
        o+=[(c,float(r['t_min'])) for r in q(f"select t_min from ivoa.obscore where obs_collection='{c}' and contains(point('ICRS',{ra},{dec}),s_region)=1") if r.get('t_min')]
    return o
if __name__=='__main__':
    L=[('T6',53.7361913,-51.0728505),('T2b',23.7253681,-56.6830792),('L3w',69.0180638,-64.0828368)]+[(r['hosts'][0],r['ra'],r['dec']) for r in json.load(open('bd/final.json'))]
    D={}
    with T(4) as ex:
        for l,o in zip(L,ex.map(lambda l:dates(l[1],l[2]),L)):
            m=sorted({round(2000+(t-51544.5)/365.25,3) for _,t in o}); D[l[0]]=m; print(l[0],len(o),m[:8],{c[-24:]:sum(x==c for x,_ in o) for c,_ in o},flush=True)
    json.dump(D,open('bd/dates.json','w'))
