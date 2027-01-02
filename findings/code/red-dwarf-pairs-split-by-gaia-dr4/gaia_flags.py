import json,sys,collections,re,numpy as np; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as X
P=json.load(open('rdp/g.json')); ids=sorted({p[k]['source_id'] for p in P for k in 'af'}); ch=[ids[i:i+250] for i in range(0,len(ids),250)]
def run(q):
    with X(5) as x: return [dict(r) for l in x.map(lambda c:aq(q.format(','.join(c))),ch) for r in l]
M={r['source_id']:re.findall(r'\d{9,}',r['related_sources']) for r in run("select source_id,number_of_pairs,related_sources from gaiadr4.nss_multiplicity where source_id in ({})")}
S={r['source_id']:r for r in run("select source_id,astrometry_origin,unreliable_astrometry,astrometric_params,astrometric_gof_al,ruwe from gaiadr4.gaia_source where source_id in ({})")}
for p in P:
    a,f=p['a']['source_id'],p['f']['source_id']; p['mult']=f in M.get(a,[]) or a in M.get(f,[]); p['org']=[S[x]['astrometry_origin'] for x in(a,f)]; p['unr']=[S[x]['unreliable_astrometry'] for x in(a,f)]
for g in('confirmed','not confirmed'):
    C=[p for p in P if p['g']==g]; print(g,len(C),'in multiplicity',sum(p['mult'] for p in C)); print(collections.Counter(tuple(p['org'])+tuple(p['unr'])+(p['mult'],) for p in C).most_common(14))
json.dump(P,open('rdp/i.json','w'))
print([ (r['column_name'],r['description']) for r in aq("select column_name,description from tap_schema.columns where table_name='gaiadr4.nss_multiplicity' or (table_name='gaiadr4.gaia_source' and column_name in ('astrometry_origin','unreliable_astrometry'))")])
