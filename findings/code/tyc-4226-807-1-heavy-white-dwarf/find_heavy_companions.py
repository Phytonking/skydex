# heavy unseen companions: ESA orbits from positions whose mass function is large, star bright enough for single-visit velocities
import sys,json,time; sys.path[:0]=['lib']; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
N=12; M=6917528997577384320//N+1
def go(k):
    q=f"""select o.source_id,o.solution_type,o.period,o.period_error,o.eccentricity,o.eccentricity_error,o.inclination,o.arg_periastron,o.pos_ascending_node,o.t_periastron,o.semi_major_axis,o.semi_major_axis_error,o.significance,o.gof,o.tuwe,o.parallax,o.parallax_error,g.phot_g_mean_mag,g.bp_rp,g.ra,g.dec,g.radial_velocity,g.radial_velocity_error,g.rv_nb_transits,g.rv_renormalised_gof
    from gaiadr4.nss_two_body_orbit as o join gaiadr4.gaia_source as g on o.source_id=g.source_id
    where o.source_id between {k*M} and {(k+1)*M-1} and o.solution_type in ('Orbital','OrbitalAlternative') and g.phot_g_mean_mag<13.3 and g.rv_nb_transits>=8 and o.parallax>1 and power(o.semi_major_axis/o.parallax,3)/power(o.period/365.25,2)>0.13"""
    t=time.time()
    try: r=[dict(x) for x in aq(q)]; print(k,len(r),round(time.time()-t),flush=True); return r
    except Exception as e: print(k,'ERR',str(e)[:150],flush=True); return None
with T(4) as x: R=list(x.map(go,range(N)))
json.dump([r for c in R if c for r in c],open('dk/a.json','w')); print('total',sum(len(c) for c in R if c),'failed',[k for k,c in enumerate(R) if c is None])
