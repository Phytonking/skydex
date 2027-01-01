import sys,json,csv,os,numpy as np; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T; from matplotlib.path import Path; from scipy.spatial import cKDTree
F=[np.array(v) for v in json.load(open('eul/foot.json'))]; ctr=np.array([v[:4].mean(0) for v in F]); S=sorted({(int(a//6),int((d+90)//6)) for v in F for a,d in v}); print(len(S),'cells',flush=True)
def go(s):
    f=f'bd2/c_{s[0]}_{s[1]}.json'
    if os.path.exists(f): return json.load(open(f))
    r=[dict(x) for x in aq(f"SELECT source_id,ra,dec,pmra,pmdec,pmra_error,pmdec_error,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE parallax>3.3 AND parallax<6.7 AND parallax_over_error>20 AND (pmra*pmra+pmdec*pmdec)>1600 AND ra>={s[0]*6} AND ra<{s[0]*6+6} AND dec>={s[1]*6-90} AND dec<{s[1]*6-84}")]; json.dump(r,open(f,'w')); return r
R=[]
with T(6) as e:
    for x in e.map(go,S): R+=x
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
K=cKDTree(V(ctr[:,0],ctr[:,1])); ok=[]
for r in R:
    a,d=float(r['ra']),float(r['dec']); c=np.cos(np.radians(d))
    if any(Path((F[i]-(a,d))*[c,1]).contains_point((0,0),radius=.005) or Path((F[i]-(a,d))*[c,1]).contains_point((0,0)) for i in K.query_ball_point(V(a,d)[0],np.radians(.6))): ok.append(r)
w=csv.DictWriter(open('bd2/hostA.csv','w'),ok[0].keys()); w.writeheader(); w.writerows(ok); print(len(R),'in cells',len(ok),'in footprint')
