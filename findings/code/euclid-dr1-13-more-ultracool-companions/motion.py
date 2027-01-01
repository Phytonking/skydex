"""NSC DR2 mean positions against: moving with the star / standing still. Batches of 15 cones."""
import json,csv,io,sys,os,numpy as np; sys.path.insert(0,'wdl'); sys.argv=['x','1','1']
from nsc import tap; from concurrent.futures import ThreadPoolExecutor as T
R=json.load(open('bd2/cand.json')); U={r['oid']:(r['ra'],r['dec']) for r in R}; K=sorted(U); print(len(R),len(K),flush=True)
C=json.load(open('bd2/nsc.json')) if os.path.exists('bd2/nsc.json') else {}; K=[k for k in K if k not in C]
def bat(B):
    q=' or '.join(f"'t'=q3c_radial_query(ra,dec,{U[k][0]:.6f},{U[k][1]:.6f},0.0009)" for k in B)
    for t in range(3):
        try: s=tap(f"select ra,dec,raerr,decerr,pmra,pmdec,pmraerr,pmdecerr,mjd,deltamjd,ndet,zmag,ymag from nsc_dr2.object where {q}")
        except Exception as e: s='ERR '+repr(e)
        if not s.startswith('ERR'): break
    else: return None
    L=list(csv.DictReader(io.StringIO(s))); return {k:[o for o in L if np.hypot((float(o['ra'])-U[k][0])*np.cos(np.radians(U[k][1])),float(o['dec'])-U[k][1])<.00095] for k in B}
BB=[K[i:i+15] for i in range(0,len(K),15)]; bad=0
with T(5) as ex:
    for i,o in enumerate(ex.map(bat,BB)):
        if o is None: bad+=1
        else: C.update(o)
        if i%20==0: print(i,len(BB),'bad',bad,flush=True); json.dump(C,open('bd2/nsc.json','w'))
json.dump(C,open('bd2/nsc.json','w')); print('DONE bad',bad,flush=True)
