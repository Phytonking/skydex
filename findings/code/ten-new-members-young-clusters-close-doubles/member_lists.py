import json,sys,numpy as np; sys.path[:0]=['run']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
Q=[s for s in json.load(open('clu/q.json')) if not s['kn']]; S=json.load(open('clu/sys.json')); ctl={}
for c in('IC2391','IC2602','NGC2451A'): ctl[c]=[s for s in S if s['cl']==c and s['inH'] and s['r']<1 and s['G']<15][:3]
SRC={'Cantat20':'J/A+A/640/A1/nodup','Cantat18':'J/A+A/618/A93/members','Babusiaux18':'J/A+A/616/A10','Meingast21':'J/A+A/645/A84','Hunt23':'J/A+A/673/A114/members','Kerr21':'J/ApJ/917/23','Jackson22':'J/MNRAS/509/1664','Gagne18b':'J/ApJ/862/138','Heyl22':'J/ApJ/926/132','Nisak22':'J/AJ/163/278','Kounkel20':'J/AJ/160/279','Kounkel19':'J/AJ/158/122','Kim+Tarricq22':'J/A+A/659/A59','Hunt24all':'J/A+A/686/A42/members','GES-Randich18':'J/A+A/612/A99','Platais07':'J/A+A/461/509','Dobbie':'J/MNRAS/401/2013'}
def cone(s,m):
    d=m['dec']-1.5*m['pmdec']/3.6e6
    for k in range(2):
        try: return [(k.split('_')[-1],{a:b for a,b in v[0].items() if a in('Cluster','Name','Gaia','GaiaDR2','GaiaDR3','Prob','Proba','Theia','_r')}) for k,v in viz(s,f"&-c={m['ra']:.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=3",3).items() if v]
        except Exception as e: pass
    return None
def one(z):
    n,s=z; c=[bool(cone(s,m)) for v in ctl.values() for m in v[:2]]; 
    if not any(c): return n,c,None
    return n,c,[(m['cl'],m['id'],cone(s,m)) for m in Q]
with T(6) as ex:
    for n,c,r in ex.map(one,SRC.items()):
        print(n,'control',sum(c),'/',len(c),'no use' if r is None else ('hits',[(a,b,x) for a,b,x in r if x],'fail',sum(x is None for _,_,x in r)),flush=True)
