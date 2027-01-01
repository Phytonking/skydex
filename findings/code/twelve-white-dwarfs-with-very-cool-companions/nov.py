import json,csv,sys,io,subprocess,urllib.request,urllib.parse,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq; from viz import viz; from concurrent.futures import ThreadPoolExecutor as TP
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
R=json.load(open('wd5/A2.json')); Z=np.load('refs/eb/ids.npz')
U=list(csv.DictReader(open('refs/ucdc/main.csv'))); E=[dict(r,f=f) for f in('finds','taken','star_pairs','dead') for r in csv.DictReader(open(f'refs/eroske/{f}.csv')) if r.get('ra_deg')]; UM=list(csv.DictReader(open('bd/ucs/main.csv')))
def near(rows,a,d,rk,dk,r):
    o=[]
    for z in rows:
        try: q=np.hypot((float(z[rk])-a)*np.cos(np.radians(d)),float(z[dk])-d)*3600
        except Exception: continue
        if q<r: o.append((q,z))
    return sorted(o,key=lambda t:t[0])
def tap(q):
    for _ in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('http://simbad.idia.ac.za/simbad/sim-tap/sync',urllib.parse.urlencode(dict(request='doQuery',lang='adql',format='csv',query=q)).encode(),timeout=60).read().decode())))
        except Exception as e: err=e
    return [dict(main_id='SIMBAD-ERR')]
def g3(d,r=.8):
    a,de=F(d,'ra'),F(d,'dec'); dt=-1.5/3.6e6; c=np.cos(np.radians(de)); A=a+F(d,'pmra')*dt/c; De=de+F(d,'pmdec')*dt; w=r/3600
    q=aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where ra between {A-w/c} and {A+w/c} and dec between {De-w} and {De+w}")
    q=sorted(((np.hypot((F(z,'ra')-A)*c,F(z,'dec')-De)*3600,z) for z in q if abs(F(z,'phot_g_mean_mag')-F(d,'phot_g_mean_mag'))<1),key=lambda t:t[0]); return q[0][1] if q else None
def one(x):
    w,o=x['w'],x['o']; L=[]; a,de=F(o,'ra'),F(o,'dec'); wa,wd=F(w,'ra'),F(w,'dec')
    gw,go=g3(w),g3(o); x['gw'],x['go']=gw,go
    f=lambda g:'none' if not g else ('no plx' if not g['parallax'] else f"{F(g,'parallax'):.1f}±{F(g,'parallax_error'):.1f}")
    i=[int(g['source_id']) if g else -1 for g in(gw,go)]; e=[(int(Z['s1'][k]),int(Z['s2'][k]),'%.2g'%Z['rc'][k]) for k in np.nonzero(np.isin(Z['s1'],i)|np.isin(Z['s2'],i))[0]]
    L.append(f"DR3 WD {f(gw)} UCD {f(go)} | EB {[('PAIR' if set(t[:2])==set(i) else 'other')+str(t) for t in e]}")
    for k,(rows,rk,dk) in dict(UCDC=(U,'ra','dec'),ER=(E,'ra_deg','dec_deg'),UCS=(UM,'ra_j2000_formula','dec_j2000_formula')).items():
        for q,z in near(rows,a,de,rk,dk,25)[:2]: L.append(f"{k} {q:.1f}\" {z.get('sys_num') or z.get('name')} {z.get('has_higher_mass_companion','')}")
    s=set()
    for sid in {w['source_id'],o['source_id'],*[str(t) for t in i if t>0]}:
        s|={('W:' if sid in(w['source_id'],str(i[0])) else 'U:')+z.split('findings/')[-1] for z in subprocess.run(['git','-C','../skydex','grep','-l',sid,'upstream/main','--','findings'],capture_output=True,text=True).stdout.split()}
    L.append('SKY '+str(sorted(s)[:8]))
    for tb in('nss_resolved_pair','gbms_multiples'):
        try:
            col={'nss_resolved_pair':None,'gbms_multiples':None}
            L.append(tb+' '+str(x['tb'].get(tb)))
        except Exception as ex: pass
    a0=wa-17.5*F(w,'pmra')/3.6e6/np.cos(np.radians(wd)); d0=wd-17.5*F(w,'pmdec')/3.6e6; rs=max(12,min(x['sep']+10,200))
    for c,r_ in(('B/wds/wds',rs),('J/ApJS/235/6/catalog',20),('J/A+A/657/A7/tablea3',20),('J/A+A/657/A7/tablea2',20),('J/MNRAS/508/3877/maincat',5)):
        try:
            for t,v in viz(c,f'&-c={a0}+{d0}&-c.rs={r_}&-out.add=_r',30).items():
                for r in v:
                    if 'A7' in c and r.get('EDR3-Source')==r.get('EDR3-Parent'): continue
                    L.append(t+' '+str({k:z for k,z in r.items() if z and k in('_r','WDS','Disc','Comp','sep2','mag1','mag2','ID','Sep','Vmag','EDR3-Source','EDR3-Parent','WDJname','Pwd','TeffH','MassH','TeffHe')}))
        except Exception as ex: L.append(c+' ERR')
    for (A,D,r_,n) in((wa,wd,6,'W'),(a,de,6,'U')):
        for z in tap(f"select oid,main_id,otype,sp_type,ra,dec from basic where contains(point('ICRS',ra,dec),circle('ICRS',{A},{D},{r_/3600}))=1"):
            b=tap(f'select top 200 "bibcode","title" from ref join has_ref on oidbibref=oidbib where oidref={z["oid"]} order by "year" desc') if z.get('oid') else []
            L.append(f"SIM-{n} {z.get('main_id')} {z.get('otype')} {z.get('sp_type')} refs{len(b)} "+str([(t.get('bibcode'),(t.get('title') or '')[:80]) for t in b if any(q in (t.get('title') or '').lower() for q in('companion','binar','brown','ultracool','multipl','wide','l dwarf','moving','low-mass'))][:5]))
    return x,L
allid=[int(x[k]['source_id']) for x in R for k in('w','o')]
cols={t:[r['column_name'] for r in aq(f"select column_name from tap_schema.columns where table_name='gaiadr4.{t}'")] for t in('nss_resolved_pair','gbms_multiples')}
print(cols)
T={}
for t,c in cols.items():
    k=[z for z in c if 'source_id' in z]; q=' or '.join(f"{z} in ({','.join(map(str,allid))})" for z in k)
    T[t]=[{z:r[z] for z in k+[y for y in c if y in('separation','comp_id','system_id','n_components')]} for r in map(dict,aq(f"select * from gaiadr4.{t} where {q}"))]
for x in R: x['tb']={t:[tuple(r.values()) for r in v if x['w']['source_id'] in map(str,r.values()) or x['o']['source_id'] in map(str,r.values())][:2] for t,v in T.items()}
out=[]
with TP(5) as ex:
    for x,L in ex.map(one,sorted(R,key=lambda x:x['au'])):
        print(f"\n### {x['w']['source_id']} + {x['o']['source_id']} {F(x['w'],'ra'):.4f} {F(x['w'],'dec'):.4f} {x['sep']:.1f}\" {x['au']:.0f}au {1000/F(x['w'],'parallax'):.0f}pc G{F(x['w'],'phot_g_mean_mag'):.1f}+{F(x['o'],'phot_g_mean_mag'):.1f}",flush=True); [print('  ',l[:520]) for l in L]; x['L']=L; out.append(x)
json.dump(out,open('wd5/nov.json','w'),default=str)
