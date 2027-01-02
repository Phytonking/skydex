import json,math,sys,csv; sys.path[:0]=['lib','run']; from aip_tap import aq; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=[r for r in json.load(open('irg/f.json')) if r['source_id']!='3632534595649836160']; NM={l['gaia_dr4']:l['name'] for l in csv.DictReader(open('irg/stars.csv'))}
def g(r):
    a,d,p=F(r,'ra'),F(r,'dec'),F(r,'parallax'); rad=min(20000*p/1000/3600,.5)   # 20,000 au
    q=aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,pmra_error,pmdec_error,phot_g_mean_mag,bp_rp,ruwe from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},{rad})) and parallax>{p*.7} and source_id<>{r['source_id']}")
    o=[]
    for x in q:
        s=math.hypot((F(x,'ra')-a)*math.cos(math.radians(d)),F(x,'dec')-d)*3600; au=s*1000/p; dp=abs(F(x,'parallax')-p)/math.hypot(F(x,'parallax_error'),F(r,'parallax_error')); dm=math.hypot(F(x,'pmra')-F(r,'pmra'),F(x,'pmdec')-F(r,'pmdec')); dv=4.74*dm/p; lim=42*math.sqrt(1.5/max(au,10))+3*4.74*.5/p
        if dp<4 and dv<max(lim,2): o.append((x,s,au,dp,dm,dv,lim))
    return o
W=[]
with T(5) as ex:
    for r,o in zip(P,ex.map(g,P)):
        for x,s,au,dp,dm,dv,lim in o:
            print(NM[r['source_id']],r['source_id'],'+',x['source_id'],f"sep {s:.1f}\" {au:.0f} au dplx {dp:.1f}s dpm {dm:.2f} dv {dv:.2f} (<{lim:.2f}) G {F(x,'phot_g_mean_mag'):.2f} bprp {F(x,'bp_rp'):.2f} MG {F(x,'phot_g_mean_mag')+5*math.log10(F(x,'parallax'))-10:.2f} plx {x['parallax']} ruwe {x['ruwe']}"); W.append((r,x,s,au,dp,dm,dv))
json.dump(W,open('irg/pairs.json','w'))
for r,x,*_ in W:
    d=F(r,'dec'); e=viz('J/MNRAS/506/2269',f"&-c={F(r,'ra'):.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=60",5); print(NM[r['source_id']],'El-Badry:',[{k:z[k] for k in list(z)[:12]} for v in e.values() for z in v])
