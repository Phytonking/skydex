"""stars around the dwarfs that lie outside the finished sky cells"""
import sys,json,os,re,time,csv; sys.path[:0]=['lib','byw']; import numpy as np, aip; from aip_tap import vot; from concurrent.futures import ThreadPoolExecutor as T
B=json.load(open('byw/b.json')); os.makedirs('byw/r',exist_ok=True)
def cell(a,d): return f'byw/h/{int(a//12)*12}_{int((d+90)//10)*10-90}.json'
Q=[b for b in B if not os.path.exists(cell(b['ra'],b['dec']))]; print(len(Q),'dwarfs to query',flush=True)
def go(b):
    f=f"byw/r/{b['n']}.json"
    if os.path.exists(f): return 1
    d=min(b['D'] or [60])/1.5; r=min(.9,max(.06,30000/max(d,8)/3600)); c=np.cos(np.radians(b['dec'])); ra,de=b['ra'],b['dec']
    q=f"SELECT source_id,ra,dec,pmra,pmdec,pmra_error,pmdec_error,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE ra>{ra-r/c} AND ra<{ra+r/c} AND dec>{de-r} AND dec<{de+r} AND parallax>7 AND parallax_over_error>20 AND (pmra*pmra+pmdec*pmdec)>1600"
    for k in range(8):
        try:
            u,_=aip._call(aip.TAP,dict(REQUEST='doQuery',LANG='ADQL',QUERY=q,PHASE='RUN'),timeout=40); t=time.time()
            while time.time()-t<90:
                x=aip._call(u,timeout=40)[1]; ph=re.search(r'<uws:phase>(\w+)',x).group(1)
                if ph=='COMPLETED':
                    n=int(re.search(r'id="nrows">(\d+)',x).group(1)); z=[] if n==0 else vot(aip._call(u.rstrip('/')+'/results/votable',timeout=60)[1]); assert len(z)==n; json.dump([dict(y) for y in z],open(f,'w')); return 1
                if ph in('ERROR','ABORTED'): raise RuntimeError(ph)
                time.sleep(1)
        except Exception as e: time.sleep(2+2*k)
    print('FAIL',b['n'],flush=True); return 0
with T(5) as ex: R=list(ex.map(go,Q))
print('done',sum(R),'of',len(Q))
