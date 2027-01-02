"""flags(ids) -> {DR4 id: dict(origin, unreliable, linked=[ids Gaia's nss_multiplicity ties it to])}. Check BEFORE publishing any pair."""
import sys,re,os; sys.path.insert(0,os.path.dirname(__file__)); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as E
def flags(ids,n=250):
    ids=sorted({str(i) for i in ids}); c=[','.join(ids[i:i+n]) for i in range(0,len(ids),n)]
    with E(5) as x:
        A=[r for l in x.map(lambda q:aq(f"select source_id,astrometry_origin,unreliable_astrometry from gaiadr4.gaia_source where source_id in ({q})"),c) for r in l]
        B={r['source_id']:re.findall(r'\d{9,}',r['related_sources']) for l in x.map(lambda q:aq(f"select source_id,related_sources from gaiadr4.nss_multiplicity where source_id in ({q})"),c) for r in l}
    return {r['source_id']:dict(origin=r['astrometry_origin'],unreliable=r['unreliable_astrometry']=='True',linked=B.get(r['source_id'],[])) for r in A}
