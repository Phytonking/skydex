# all DR4 white-dwarf-like sources within ~143 pc
import sys,json,os,time; sys.path[:0]=['lib']; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
C='source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,phot_rp_mean_mag,phot_bp_mean_mag,bp_rp,ruwe,visibility_periods_used,astrometric_excess_noise,ipd_frac_multi_peak'
def go(k):
    p=f'wd5/u/{k:03d}.json'
    if os.path.exists(p): return len(json.load(open(p)))
    a,b=k*3,k*3+3
    try: R=aq(f"select {C} from gaiadr4.gaia_source where parallax>6.5 and parallax_over_error>4 and pmra*pmra+pmdec*pmdec>625 and parallax_error<2 and phot_g_mean_mag+5*log10(parallax)-10>15.2 and phot_g_mean_mag-phot_rp_mean_mag>1.25 and ra>={a} and ra<{b}")
    except Exception as e: print(k,repr(e)[:150],flush=True); return -1
    json.dump([dict(r) for r in R],open(p,'w')); return len(R)
t=time.time()
with T(5) as ex: n=list(ex.map(go,range(120)))
print(sum(x for x in n if x>0),'failed',[i for i,x in enumerate(n) if x<0],round(time.time()-t),'s',flush=True)
