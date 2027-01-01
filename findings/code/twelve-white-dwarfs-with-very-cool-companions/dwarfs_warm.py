import sys,json,csv,os,time; sys.path[:0]=['lib']; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
C='source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,phot_rp_mean_mag,phot_bp_mean_mag,ruwe,visibility_periods_used,astrometric_excess_noise,ipd_frac_multi_peak'
def go(k):
    p=f'new4/w/{k:03d}.json'
    if os.path.exists(p): return len(json.load(open(p)))
    a,b=(k*5,k*5+5) if k<100 else (265+(k-100)*.5,265.5+(k-100)*.5)
    try: R=aq(f"select {C} from gaiadr4.gaia_source where parallax>8 and parallax_over_error>10 and phot_g_mean_mag+5*log10(parallax)-10 >15.3 and phot_g_mean_mag+5*log10(parallax)-10<=16.5 and phot_g_mean_mag-phot_rp_mean_mag>1.25 and sqrt(pmra*pmra+pmdec*pmdec)>30 and ruwe<1.8 and visibility_periods_used>=12 and ra>={a} and ra<{b}")
    except Exception as e: print(k,repr(e)[:150],flush=True); return -1
    json.dump(R,open(p,'w')); return len(R)
t=time.time()
with T(5) as ex: n=list(ex.map(go,list(range(100,130)) if len(sys.argv)>1 else range(72)))
print(sum(x for x in n if x>0),'dwarfs; failed',n.count(-1),round(time.time()-t),'s',flush=True)
