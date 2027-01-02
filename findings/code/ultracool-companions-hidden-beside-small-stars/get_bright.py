import sys,json,math; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
C='source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,bp_rp,ruwe'
def q(z):
    lo,w=z
    for k in range(6):
        try: return [dict(r) for r in aq(f"select {C} from gaiadr4.gaia_source where parallax>9.3 and parallax_over_error>15 and phot_g_mean_mag<20 and ra>={lo} and ra<{lo+w}")]
        except Exception as e: err=e
    print('ERR',lo,repr(err)[:90],flush=True); return []
B=[(a,2) for a in range(0,240,2)]+[(240+.5*i,.5) for i in range(120)]+[(a,2) for a in range(300,360,2)]
R=[]
for n,z in enumerate(T(5).map(q,B)):
    R+=z
    if n%40==0: print(n,len(R),flush=True)
json.dump(R,open('cuc/c.json','w')); print('done',len(R))
