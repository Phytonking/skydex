import sys,json,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
C='source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag bp_rp ruwe radial_velocity radial_velocity_error visibility_periods_used'.split()
def q(b):
    a,d=b; 
    for k in range(3):
        try: return [dict(r) for r in aq(f"select {','.join(C)} from gaiadr4.gaia_source where parallax between 15.5 and 32 and parallax_over_error>8 and ra between {a} and {a+8} and dec between {d} and {d+10}")]
        except Exception as e: err=e
    print('ERR',b,repr(err)[:100]); return []
if __name__=='__main__':
    R=[r for z in T(5).map(q,[(a,d) for a in range(32,104,8) for d in range(-12,48,10)]) for r in z]; print(len(R)); json.dump(R,open('clu/hy4.json','w'))
