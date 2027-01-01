import sys,json,os,csv; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
S=[(a,d) for a in range(0,360,12) for d in range(-90,90,10)]; import random; random.shuffle(S); os.makedirs('byw/h',exist_ok=True)
import time,re,aip
from aip_tap import vot
def one(a,d):
    q=f"SELECT source_id,ra,dec,pmra,pmdec,pmra_error,pmdec_error,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE parallax>7 AND parallax_over_error>20 AND (pmra*pmra+pmdec*pmdec)>1600 AND ra>={a} AND ra<{a+3} AND dec>={d} AND dec<{d+10}"
    for k in range(5):
        try:
            u,_=aip._call(aip.TAP,dict(REQUEST='doQuery',LANG='ADQL',QUERY=q,PHASE='RUN'),timeout=60); t=time.time()
            while time.time()-t<240:
                x=aip._call(u,timeout=60)[1]; ph=re.search(r'<uws:phase>(\w+)',x).group(1)
                if ph=='COMPLETED':
                    n=int(re.search(r'id="nrows">(\d+)',x).group(1)); r=[] if n==0 else vot(aip._call(u.rstrip('/')+'/results/votable',timeout=120)[1]); assert len(r)==n; return r
                if ph in('ERROR','ABORTED'): raise RuntimeError(ph)
                time.sleep(1.5)
            raise RuntimeError('slow '+ph)
        except Exception as e: print(a,d,repr(e)[:120],flush=True); time.sleep(3)
def go(s):
    f=f'byw/h/{s[0]}_{s[1]}.json'
    if os.path.exists(f): return json.load(open(f))
    r=[]
    for a0 in range(s[0],s[0]+12,3):
        x=one(a0,s[1])
        if x is None: r=None; break
        r+=x
    if r is None: print('FAIL',s,flush=True); return []
    json.dump([dict(x) for x in r],open(f,'w')); return r
R=[]
with T(6) as e:
    for x in e.map(go,S): R+=x
w=csv.DictWriter(open('byw/host.csv','w'),R[0].keys()); w.writeheader(); w.writerows(R); print(len(R),'hosts')
