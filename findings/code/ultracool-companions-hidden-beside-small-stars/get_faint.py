import sys,json,math; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
C='source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag phot_bp_mean_mag phot_rp_mean_mag bp_rp ruwe visibility_periods_used astrometric_excess_noise ipd_frac_multi_peak'.split()
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
def q(z):
    lo,w=z
    for k in range(5):
        try: return [dict(r) for r in aq(f"select {','.join(C)} from gaiadr4.gaia_source where parallax>10 and parallax_over_error>10 and visibility_periods_used>=15 and phot_g_mean_mag>17.5 and ra>={lo} and ra<{lo+w}")]
        except Exception as e: err=e
    print('ERR',lo,repr(err)[:90],flush=True); return []
B=[(a,2) for a in range(0,240,2)]+[(240+.5*i,.5) for i in range(120)]+[(a,2) for a in range(300,360,2)]
R=[]
for n,z in enumerate(T(5).map(q,B)):
    R+=[r for r in z if F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10>14.3]
    if n%40==0: print(n,len(R),flush=True)
json.dump(R,open('cuc/a.json','w')); n=[r for r in R if F(r,'phot_rp_mean_mag')!=F(r,'phot_rp_mean_mag')]; print('done',len(R),'no RP',len(n))
