import json,sys,collections,numpy as np; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as X
P=json.load(open('rdp/a.json')); ids=sorted({p[k]['source_id'] for p in P for k in 'af'}); ch=[ids[i:i+250] for i in range(0,len(ids),250)]; print(len(ids),flush=True)
def run(q):
    with X(5) as x: return [dict(r) for l in x.map(lambda c:aq(q.format(','.join(c))),ch) for r in l]
g3={r['source_id']:r for r in run("select source_id,parallax,parallax_error,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where source_id in ({})")}; print('dr3',len(g3),flush=True)
g4={r['source_id']:r for r in run("select source_id,pseudocolour,ipd_frac_multi_peak,visibility_periods_used,astrometric_excess_noise from gaiadr4.gaia_source where source_id in ({})")}; print('dr4',len(g4),flush=True)
res=set(); opt=set()
for t,S in(('nss_resolved_pair',res),('nss_resolved_pair_supp',res),('optical_pair',opt)):
    for r in run(f"select source_id,source_id_secondary from gaiadr4.{t} where source_id in ({{}})"): S.add(frozenset((r['source_id'],r['source_id_secondary'])))
    print(t,len(S),flush=True)
for p in P:
    k=frozenset((p['a']['source_id'],p['f']['source_id'])); p['res']=k in res; p['opt']=k in opt
    for x in 'af': p['g3'+x]=g3.get(p[x]['source_id']); p['x'+x]=g4.get(p[x]['source_id'])
json.dump(P,open('rdp/b.json','w')); print('in ESA resolved',sum(p['res'] for p in P),'optical',sum(p['opt'] for p in P)); N=[p for p in P if not p['res']]; print('neither',len(N),np.histogram([p['sep'] for p in N],[.15,.25,.4,.65,1,1.5,2,3,5,10]))
