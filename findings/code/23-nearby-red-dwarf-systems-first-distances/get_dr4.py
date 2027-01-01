import sys,json,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
C='source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag bp_rp ruwe visibility_periods_used astrometric_excess_noise ipd_frac_multi_peak radial_velocity'.split()
def q(z):
    lo,hi,s=z; w='parallax>25' if s>0 else 'parallax<-25'
    for k in range(3):
        try: return [dict(r) for r in aq(f"select {','.join(C)} from gaiadr4.gaia_source where {w} and abs(parallax_over_error)>10 and ra>={lo} and ra<{hi}")]
        except Exception as e: err=e
    print('ERR',z,repr(err)[:90]); return []
R=[]
for i in range(0,360,20):
    z=[r for y in T(5).map(q,[(i+k*4,i+k*4+4,1) for k in range(5)]) for r in y]; R+=z; print(i,len(z),flush=True)
json.dump(R,open('nbr/dr4.json','w')); print('positive',len(R),flush=True)
N=[r for z in T(5).map(q,[(i*15,i*15+15,-1) for i in range(24)]) for r in z]; json.dump(N,open('nbr/neg.json','w')); print('negative',len(N),sum(float(r['visibility_periods_used'])>=10 for r in N))
