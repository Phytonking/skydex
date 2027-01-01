"""older positions of each candidate (VHS, VIKING, DES, NSC, CatWISE, 2MASS) against two hypotheses: moving with the host, or fixed"""
import json,csv,sys,time,numpy as np,re; sys.path.insert(0,'run'); sys.path.insert(0,'wdl'); sys.argv=['x','1','1']
from concurrent.futures import ThreadPoolExecutor as T
exec(open('bd/an2.py').read().split('for a,b in')[0]); H={r['source_id']:r for r in csv.DictReader(open('bd/host.csv'))}
from nsc import tap; import io
C=[r for r in R if ok(r)]; print(len(C))
def nsc(r):
    s=tap(f"select ra,dec,raerr,decerr,pmra,pmdec,pmraerr,pmdecerr,mjd,deltamjd,ndet,imag,zmag,ymag from nsc_dr2.object where 't'=q3c_radial_query(ra,dec,{r['ra']:.6f},{r['dec']:.6f},0.0007)"); return list(csv.DictReader(io.StringIO(s))) if not s.startswith('ERR') else None
def meas(r):
    s=tap(f"select m.ra,m.dec,m.raerr,m.decerr,m.mjd,m.filter from nsc_dr2.meas m where 't'=q3c_radial_query(m.ra,m.dec,{r['ra']:.6f},{r['dec']:.6f},0.0007)"); return list(csv.DictReader(io.StringIO(s))) if not s.startswith('ERR') else None
def bat(B):
    q=' or '.join(f"'t'=q3c_radial_query(ra,dec,{r['ra']:.6f},{r['dec']:.6f},0.0007)" for r in B); s=tap(f"select ra,dec,raerr,decerr,pmra,pmdec,pmraerr,pmdecerr,mjd,deltamjd,ndet,imag,zmag,ymag from nsc_dr2.object where {q}"); L=[] if s.startswith('ERR') else list(csv.DictReader(io.StringIO(s)))
    if s.startswith('ERR'): print(s[:200])
    return [[o for o in L if np.hypot((float(o['ra'])-r['ra'])*np.cos(np.radians(r['dec'])),float(o['dec'])-r['dec'])<.0008] for r in B]
with T(4) as ex: N=sum(ex.map(bat,[C[i:i+15] for i in range(0,len(C),15)]),[])
out=[]
for r,n in zip(C,N):
    h=H[r['s']]; pa,pd=float(h['pmra']),float(h['pmdec']); c=np.cos(np.radians(r['dec'])); best=None
    for o in n or []:
        t=2000+(float(o['mjd'])-51544.5)/365.25; dt=2024.7-t; dx=(r['ra']-float(o['ra']))*c*3.6e6; dy=(r['dec']-float(o['dec']))*3.6e6; e=np.hypot(25,1e3*float(o['raerr'] or .03)); pm=np.hypot(pa,pd)*dt
        fx=np.hypot(dx,dy)/e; co=np.hypot(dx-pa*dt,dy-pd*dt)/e; b=dict(t=round(t,1),dx=round(dx),dy=round(dy),e=round(e),ex=(round(pa*dt),round(pd*dt)),fixed=round(fx,1),comove=round(co,1),nd=o['ndet'],pm=(o['pmra'][:6],o['pmdec'][:6],o['pmraerr'][:4]),hpm=(round(pa),round(pd)))
        if best is None or min(co,fx)<min(best['comove'],best['fixed']): best=b
    r['nsc']=best; out.append(r)
json.dump(out,open('bd/mot.json','w'))
for r in sorted(out,key=lambda r:(r['fk'],(r['nsc'] or {}).get('comove',999)-(r['nsc'] or {}).get('fixed',0))):
    print('FAKE' if r['fk'] else 'real',r['s'],f"sep{r['sep']:.1f} V-J{r['v']-r['j']:.1f} J{r['j']:.1f} MJ{r['MJ']:.1f}",r['nsc'])
