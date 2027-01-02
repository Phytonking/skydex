import sys,json; sys.path.insert(0,'lib'); from aip_tap import aq
S=[dict(x) for x in aq("select source_id,ra,dec,l,b,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,ipd_frac_multi_peak,visibility_periods_used,radial_velocity,radial_velocity_error,rv_nb_transits from gaiadr4.gaia_source where parallax>20 and phot_g_mean_mag<17.5 and ruwe>2 and parallax_error<1")]
print('wobbly',len(S)); ids=[str(s['source_id']) for s in S]; lab={}
for t,ks in(('nss_two_body_orbit',1),('nss_two_body_orbit_supp',1),('nss_multiple_orbits',1),('nss_multiple_orbits_supp',1),('nss_acceleration_astro',1),('nss_acceleration_astro_supp',1),('nss_resolved_pair',2)):
    n=0
    for k in range(0,len(ids),300):
        I=','.join(ids[k:k+300])
        for c in(['source_id'] if ks==1 else['source_id','source_id_secondary']):
            for x in aq(f"select {c} as s from gaiadr4.{t} where {c} in ({I})"): lab.setdefault(str(dict(x)['s']),set()).add(t); n+=1
    print(t,n,flush=True)
for s in S: s['tabs']=sorted(lab.get(str(s['source_id']),[]))
json.dump(S,open('orp/a.json','w'),default=str); N=[s for s in S if not set(s['tabs'])-{'nss_multiplicity','nss_non_linear_spectro'}]; print('no ESA solution',len(N),'of those linked',sum('nss_multiplicity' in s['tabs'] for s in N))
import collections; print(collections.Counter(tuple(s['tabs']) for s in S).most_common(15))
import os,aip
P=lambda i:any(os.path.exists(f'{d}/{i}_EPOCH_ASTROMETRY.csv') for d in('orp/ep','wob/ep','hvy/ep','wgh/ep'))
ids=[str(s['source_id']) for s in N if int(s['visibility_periods_used'] or 0)>=12 and not P(str(s['source_id']))]; print('download',len(ids),flush=True)
for k in range(0,len(ids),180):
    for t in range(3):
        try: f,m=aip.fetch(ids[k:k+180],'EPOCH_ASTROMETRY','orp/ep'); print(k,len(f),len(m),flush=True); break
        except Exception as e: print('err',str(e)[:100],flush=True)
print('DONE')
