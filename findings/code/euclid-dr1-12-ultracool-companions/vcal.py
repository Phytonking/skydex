"""offset of the VHS positions from Gaia DR4 around each companion, from neighbouring stars moved to the VHS date"""
import sys,json,numpy as np; sys.path[:0]=['run','lib']
from viz import viz; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
f=lambda x,k:float(x[k]) if x.get(k) not in(None,'') else np.nan
def go(s):
    ra,dec=s['ra'],s['dec']; c=np.cos(np.radians(dec)); v0=[x for x in (s['vhs'] or [])] if isinstance(s['vhs'],list) else []
    if not v0: return s['hosts'][0],None
    G=aq(f"SELECT source_id,ra,dec,pmra,pmdec FROM gaiadr4.gaia_source WHERE ra>{ra-.15/c} AND ra<{ra+.15/c} AND dec>{dec-.15} AND dec<{dec+.15} AND phot_g_mean_mag<20.5 AND pmra_error<1"); g=np.array([[float(x[k]) for k in('ra','dec','pmra','pmdec')] for x in G])
    S=viz('II/367/vhs_dr5',f"&-c={ra:.6f}{dec:+.6f}&-c.rm=8",20000); V=[x for y in S.values() for x in y]
    X=[]
    for x in V:
        t=np.nanmean([f(x,k) for k in('JMJD','HMJD','KsMJD')]); 
        if not np.isfinite(t): continue
        dt=2000+(t-51544.5)/365.25-2017.5; r=np.c_[(f(x,'RAJ2000')-g[:,0])*c*3.6e6-g[:,2]*dt,(f(x,'DEJ2000')-g[:,1])*3.6e6-g[:,3]*dt]; i=np.hypot(*r.T).argmin()
        if np.hypot(*r[i])<700: X.append([t,*r[i]])
    X=np.array(X); m=min(v0,key=lambda x:f(x,'_r')); t=np.nanmean([f(m,k) for k in('JMJD','HMJD','KsMJD')]); u=abs(X[:,0]-t)<200; o=np.median(X[u,1:],0); return s['hosts'][0],dict(off=o.tolist(),scat=(1.48*np.median(abs(X[u,1:]-o),0)).tolist(),n=int(u.sum()))
with T(3) as ex: R={}
for s in json.load(open('bd/phot.json')):
    try: k,v=go(s); R[k]=v; print(k,v,flush=True)
    except Exception as e: print(s['hosts'][0],'ERR',str(e)[:80],flush=True)
json.dump(R,open('bd/vcal.json','w'))
