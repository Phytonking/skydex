# control: same kind of ESA orbits, but with light companions that cannot shine enough to matter (small mass function); the amplitude ratio must come out at 1
import sys,json,os,time; sys.path[:0]=['lib']; from aip_tap import aq; import cdn; from concurrent.futures import ThreadPoolExecutor as T
M=6917528997577384320//4+1
def q(k): return [dict(x) for x in aq(f"""select top 45 o.source_id,o.solution_type,o.period,o.period_error,o.eccentricity,o.eccentricity_error,o.inclination,o.arg_periastron,o.pos_ascending_node,o.t_periastron,o.semi_major_axis,o.semi_major_axis_error,o.significance,o.gof,o.tuwe,o.parallax,o.parallax_error,g.phot_g_mean_mag,g.bp_rp,g.ra,g.dec,g.radial_velocity_error,g.rv_nb_transits from gaiadr4.nss_two_body_orbit as o join gaiadr4.gaia_source as g on o.source_id=g.source_id
 where o.source_id between {k*M} and {(k+1)*M-1} and o.solution_type='Orbital' and g.phot_g_mean_mag<11.5 and g.rv_nb_transits>=20 and o.parallax between 2 and 8 and o.period between 150 and 900 and o.significance>40 and g.bp_rp between 0.6 and 1.0 and g.phot_g_mean_mag+5*log10(o.parallax)-10>3.3 and power(o.semi_major_axis/o.parallax,3)/power(o.period/365.25,2) between 0.004 and 0.02""")]
with T(4) as x: R=[r for c in x.map(q,range(4)) for r in c]
json.dump(R,open('dk/k.json','w')); print('control stars',len(R),flush=True); I=[r['source_id'] for r in R]
def g(c): f,m=cdn.fetch(c,'EPOCH_PARAMETERS_RVS_SINGLE','dk/rvc'); return len(f)
with T(4) as x: print(sum(x.map(g,[I[a::8] for a in range(8)])),flush=True)
os._exit(0)
