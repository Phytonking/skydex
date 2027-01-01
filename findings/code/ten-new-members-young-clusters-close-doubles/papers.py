import json,csv,io,time,math,sys,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
KW=dict(ComaBer=('coma','melotte 111','berenic'),Pleiades=('pleiad','melotte 22'),Praesepe=('praesepe','m44','ngc 2632','beehive'),AlphaPer=('per','melotte 20'),IC2602=('ic 2602','theta car'),IC2391=('ic 2391','ic2391','omicron vel'),Blanco1=('blanco',),NGC2451A=('ngc 2451','2451'))
CC=('open cluster','members','membership','clusters')
def tap(q):
    for k in range(3):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('http://simbad.idia.ac.za/simbad/sim-tap/sync',urllib.parse.urlencode(dict(request='doQuery',lang='adql',format='csv',query=q)).encode(),timeout=60).read().decode())))
        except Exception as e: err=e; time.sleep(3)
    return [{'ERR':repr(err)}]
def sim(m):
    d=F(m,'dec'); a=F(m,'ra')-17.5*F(m,'pmra')/3.6e6/math.cos(math.radians(d)); d-=17.5*F(m,'pmdec')/3.6e6; o=[]
    for s in tap(f"select top 4 oid,main_id,otype from basic where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0012))=1"):
        if 'oid' not in s: o.append(('ERR','',0,0,'')); continue
        R=[(r.get('title')or'').lower() for r in tap(f'select top 400 "title" from ref join has_ref on oidbibref=oidbib where oidref={s["oid"]}')]
        h=sum(any(k in t for k in KW[m['cl']]) for t in R); g=sum(any(k in t for k in CC) for t in R); o.append((s['main_id'],s['otype'],len(R),h,g))
    return o
for nm in sys.argv[1:]:
    L=[m for m in json.load(open(f'clu/m_{nm}.json')) if m['st']!='ok']
    for m,o in zip(L,T(6).map(sim,L)): m['sim']=o
    json.dump(L,open(f'clu/s_{nm}.json','w')); kn=[m for m in L if any(x[3] or x[4] or x[0]=='ERR' for x in m['sim'])]; print('##',nm,'lost',len(L),'with cluster papers',len(kn),'none',len(L)-len(kn),flush=True)
    for m in L:
        if m not in kn: print(m['source_id'],f"G{F(m,'phot_g_mean_mag'):.1f} c{F(m,'bp_rp'):.2f} plx{F(m,'parallax'):.2f}±{F(m,'parallax_error'):.2f} dv{m['ddv']:.2f}±{m['eev']:.2f} rv{F(m,'radial_velocity'):.1f}",m['st'],m['nss'],m['sim'],flush=True)
