import json,sys,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
from scipy.spatial import cKDTree
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
R=[r for r in json.load(open('nbr/dr4.json')) if F(r,'visibility_periods_used')>=12 and F(r,'parallax_error')<1 and np.hypot(F(r,'pmra'),F(r,'pmdec'))>40]
ids=[r['source_id'] for r in R]; G={}
def q(i):
    for k in range(3):
        try: return [dict(r) for r in aq(f"select source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where source_id in ({','.join(ids[i:i+200])})")]
        except Exception as e: err=e
    print('ERR',repr(err)[:80]); return []
for z in T(5).map(q,range(0,len(ids),200)):
    for r in z: G[r['source_id']]=r
print('same id in DR3',len(G),'of',len(R),flush=True)
ok=[r for r in R if F(G.get(r['source_id'],{}),'parallax')>22]; bad=[r for r in R if not F(G.get(r['source_id'],{}),'parallax')>22]; print('fine in DR3',len(ok),'not',len(bad))
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
TR=cKDTree(V(np.array([F(r,'ra') for r in ok]),np.array([F(r,'dec') for r in ok])))
def cone(r):
    d=F(r,'dec')-1.5*F(r,'pmdec')/3.6e6; a=F(r,'ra')-1.5*F(r,'pmra')/3.6e6/np.cos(np.radians(d))
    for k in range(3):
        try: return [dict(z) for z in aq(f"select source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0008))")]
        except Exception as e: pass
    return None
for r,z in zip(bad,T(5).map(cone,bad)): r['g3']=z
for r in bad:
    w=TR.query(V(np.array([F(r,'ra')]),np.array([F(r,'dec')])))[0][0]; r['near_ok']=float(np.degrees(w)*3600)
json.dump(bad,open('nbr/bad.json','w'))
new=[r for r in bad if r['g3'] is not None and not any(F(z,'parallax')>22 for z in r['g3']) and r['near_ok']>120]
print('no DR3 parallax within 3 arcsec either and no near companion known',len(new),'| with near DR3 star',sum(r['near_ok']<=120 for r in bad),'fail',sum(r['g3'] is None for r in bad))
json.dump(new,open('nbr/new.json','w'))
