import sys,json; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as E
C='source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,ruwe,visibility_periods_used,ipd_frac_multi_peak,pseudocolour,pseudocolour_error,b'
def f(lo,w=10):
    q=f"select {C} from gaiadr4.gaia_source where parallax>5 and parallax_over_error>8 and visibility_periods_used>=15 and ra>={lo} and ra<{lo+w} and phot_g_mean_mag+5*log10(parallax)-10>10 and (bp_rp is null or phot_g_mean_mag+5*log10(parallax)-10>6+5*bp_rp)"
    try: r=[dict(x) for x in aq(q)]
    except Exception as e:
        print(lo,w,repr(e)[:200],flush=True)
        if w<2: return None
        a,b=f(lo,w/2),f(lo+w/2,w/2); return None if a is None or b is None else a+b
    print(lo,w,len(r),flush=True); return r
with E(5) as x: R=list(x.map(f,range(0,360,10)))
print('failed',[i*10 for i,r in enumerate(R) if r is None]); A=[r for l in R if l for r in l]; json.dump(A,open('dwd/a.json','w')); print(len(A),sum(r['bp_rp']=='' for r in A))
