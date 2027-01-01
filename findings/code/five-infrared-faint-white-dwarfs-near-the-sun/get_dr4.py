import sys,json; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
C='source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag phot_bp_mean_mag phot_rp_mean_mag bp_rp ruwe visibility_periods_used astrometric_excess_noise pm'.split()
def q(z):
    lo,w=z
    for k in range(4):
        try: return [dict(r) for r in aq(f"select {','.join(C)} from gaiadr4.gaia_source where parallax>7.5 and parallax_over_error>10 and visibility_periods_used>=15 and ruwe<1.4 and pm>40 and phot_g_mean_mag>18.5 and ra>={lo} and ra<{lo+w}")]
        except Exception as e: err=e
    print('ERR',lo,repr(err)[:90],flush=True); return []
B=[(a,2) for a in range(0,240,2)]+[(240+.5*i,.5) for i in range(120)]+[(a,2) for a in range(300,360,2)]
R=[]
for n,z in enumerate(T(5).map(q,B)):
    R+=z
    if n%30==0: print(n,len(R),flush=True)
import math
f=lambda r,k:float(r[k]) if r.get(k) not in (None,'','None') else None
R=[r for r in R if f(r,'phot_g_mean_mag')+5*math.log10(f(r,'parallax'))-10>14.5 and (f(r,'bp_rp') is None or f(r,'bp_rp')<2.4)]
json.dump(R,open('cwd/dr4.json','w')); print(len(R))
