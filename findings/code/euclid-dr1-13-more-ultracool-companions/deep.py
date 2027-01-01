import sys,json,numpy as np; sys.path[:0]=['run','lib']
from viz import viz; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
f=lambda x,k:float(x[k]) if x.get(k) not in(None,'') else np.nan; yr=lambda m:2000+(m-51544.5)/365.25; DT=json.load(open('bd2/dates.json'))
R=json.load(open('bd2/typed.json')); W={}
for r in R:
    if r['fk']: continue
    if (r['set']=='A' and (r['sep']<25 or r['s'] in('4744397419794071296','1077469134059035136'))) or r['s'] in('4877843702949070336','4873791040527345536','4770149627088457600'): W.setdefault(r['oid'],r)
def go(r):
    ra,dec=r['ra'],r['dec']; c=np.cos(np.radians(dec)); t0=DT[r['oid']]; P=[(t0,0,0,30,'Euclid')]; b=r['nsc']; P.append((b['t'],-b['q'][0],-b['q'][1],b['e'],'NSC')); ex={}
    g=np.array([[float(x[k]) for k in('ra','dec','pmra','pmdec')] for x in aq(f"SELECT source_id,ra,dec,pmra,pmdec FROM gaiadr4.gaia_source WHERE ra>{ra-.15/c} AND ra<{ra+.15/c} AND dec>{dec-.15} AND dec<{dec+.15} AND phot_g_mean_mag<20.5 AND pmra_error<1")])
    for cat,A,D,n in(('II/367/vhs_dr5','RAJ2000','DEJ2000','VHS'),('II/365/catwise','RAPMdeg','DEPMdeg','CatWISE')):
        try: V=[x for y in viz(cat,f"&-c={ra:.6f}{dec:+.6f}&-c.rm=8",30000).values() for x in y]
        except Exception as e: ex[n]='ERR'; continue
        near=sorted([x for x in V if np.hypot((f(x,A)-ra)*c,f(x,D)-dec)*3600<3.5],key=lambda x:np.hypot((f(x,A)-ra)*c-r['nsc']['q'][0]*-1/3.6e6,f(x,D)-dec+r['nsc']['q'][1]/3.6e6))
        if not near: continue
        m=near[0]; tm=yr(np.nanmean([f(m,k) for k in('JMJD','HMJD','KsMJD','YMJD')])) if n=='VHS' else 2015.4
        if not np.isfinite(tm): continue
        X=[]
        for x in V:
            q=np.c_[(f(x,A)-g[:,0])*c*3.6e6-g[:,2]*(tm-2017.5),(f(x,D)-g[:,1])*3.6e6-g[:,3]*(tm-2017.5)]; i=np.hypot(*q.T).argmin()
            if np.hypot(*q[i])<700: X.append(q[i])
        o=np.median(X,0) if len(X)>15 else np.zeros(2); ex[n]={k:f(m,k) for k in('Jap3','e_Jap3','Ksap3','W1mproPM','W2mproPM') if k in m}; 
        if n=='VHS': s=max(60,1000*.35*(f(m,'e_Jap3') if np.isfinite(f(m,'e_Jap3')) else .2)*1.5); P.append((tm,(f(m,A)-ra)*c*3.6e6-o[0],(f(m,D)-dec)*3.6e6-o[1],s,'VHS'))
    Tm=np.array([p[0] for p in P])-2017.5; e=np.array([p[3] for p in P]); M=np.c_[np.ones(len(Tm)),Tm]/e[:,None]; C=np.linalg.inv(M.T@M); x=C@M.T@(np.array([p[1] for p in P])/e); y=C@M.T@(np.array([p[2] for p in P])/e); s=C[1,1]**.5; r.update(pmf=(float(x[1]),float(y[1]),float(s)),P=P,ex=ex); return r
with T(4) as ex: O=list(ex.map(go,W.values()))
for r in sorted(O,key=lambda r:(r['set'],r['sep'])):
    d=5*np.log10(r['plx'])-10; v=r['ex'].get('VHS') or {}; w=r['ex'].get('CatWISE') or {}; v=v if isinstance(v,dict) else {}; w=w if isinstance(w,dict) else {}
    print(r['s'],f"sep{r['sep']:.1f} d{1000/r['plx']:.0f} type {r['type']} | pm {r['pmf'][0]:.0f},{r['pmf'][1]:.0f}±{r['pmf'][2]:.0f} host {r['pm'][0]:.0f},{r['pm'][1]:.0f} fixed {np.hypot(*r['pmf'][:2])/r['pmf'][2]:.1f} co {np.hypot(r['pmf'][0]-r['pm'][0],r['pmf'][1]-r['pm'][1])/r['pmf'][2]:.1f} | J {v.get('Jap3',np.nan):.2f} MJ {v.get('Jap3',np.nan)+d:.1f} J-K {v.get('Jap3',np.nan)-v.get('Ksap3',np.nan):.2f} W1-W2 {w.get('W1mproPM',np.nan)-w.get('W2mproPM',np.nan):.2f} MW2 {w.get('W2mproPM',np.nan)+d:.1f}",[(round(p[0],1),p[4],round(p[1]),round(p[2]),round(p[3])) for p in r['P'][1:]],flush=True)
json.dump(O,open('bd2/deep.json','w'),default=float)
