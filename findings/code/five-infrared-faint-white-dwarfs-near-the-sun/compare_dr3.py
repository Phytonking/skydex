import json,sys,numpy as np,pandas as pd; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
R=list({r['source_id']:r for r in json.load(open('cwd/dr4.json'))}.values())
for r in R: r['MG']=F(r,'phot_g_mean_mag')+5*np.log10(F(r,'parallax'))-10; r['grp']=F(r,'phot_g_mean_mag')-F(r,'phot_rp_mean_mag')
# white-dwarf side: G-RP (BP is unreliable this faint); red dwarfs at M_G>15 have G-RP>1.25
W=[r for r in R if r['MG']>15 and (r['grp']<1.0 or not np.isfinite(r['grp']))]
print('all',len(R),'MG>15',sum(r['MG']>15 for r in R),'WD side',len(W),'no RP',sum(not np.isfinite(r['grp']) for r in W),flush=True)
ids=[r['source_id'] for r in W]; G={}
def q(i):
    for k in range(4):
        try: return [dict(r) for r in aq(f"select source_id,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where source_id in ({','.join(ids[i:i+200])})")]
        except Exception as e: err=e
    print('ERR',repr(err)[:80]); return []
for z in T(5).map(q,range(0,len(ids),200)):
    for r in z: G[r['source_id']]=r
M=set(pd.read_parquet('cwd/dl/gaia_dr4_200pc_wd_locus.parquet')['source_id'].astype(str))
for r in W: r['g3']=G.get(r['source_id']); r['mtl']=r['source_id'] in M
json.dump(W,open('cwd/wd.json','w'))
b=np.array([15,15.25,15.5,15.75,16,16.25,16.5,17,18,19]); mg=np.array([r['MG'] for r in W]); d=np.array([1000/F(r,'parallax') for r in W])
id3=np.array([r['g3'] is not None for r in W]); p3=np.array([F(r['g3'] or {},'parallax') for r in W]); s3=np.array([F(r['g3'] or {},'parallax')/F(r['g3'] or {},'parallax_error') for r in W]); mt=np.array([r['mtl'] for r in W]); v=np.array([int(r['visibility_periods_used']) for r in W])
for lab,m in (('<100pc',d<100),('100-133',d>=100)):
    print(lab)
    for a,c in zip(b,b[1:]):
        k=m&(mg>=a)&(mg<c); print(f'{a}-{c}',k.sum(),'no id',(k&~id3).sum(),'id,no plx',(k&id3&~np.isfinite(p3)).sum(),'DR3 snr<10',(k&(s3<10)).sum(),'in Montreal',(k&mt).sum(),'v>=18 no plx',(k&~np.isfinite(p3)&(v>=18)).sum())
