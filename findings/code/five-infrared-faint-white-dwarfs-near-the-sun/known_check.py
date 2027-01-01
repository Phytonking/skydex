"""Novelty check by position. usage: nov.py out.json id id ...   (DR4 source ids)"""
import json,math,csv,sys,re,glob,subprocess,time; sys.path[:0]=['lib','run']; from viz import viz; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
exec(open('nbr/d.py').read().split("N=json.load")[0])
out,ids=sys.argv[1],sys.argv[2:]
R={r['source_id']:dict(r) for r in aq("select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,phot_rp_mean_mag,bp_rp,ruwe,visibility_periods_used from gaiadr4.gaia_source where source_id in ("+','.join(ids)+")")}
def j(r,ep=2000): dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; return F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d)),d
sep=lambda a,b:math.hypot((a[0]-b[0])*math.cos(math.radians(b[1])),a[1]-b[1])*3600
P={i:(j(r),j(r,2016)) for i,r in R.items()}; H={i:{} for i in R}
for p in ['bd/ucs/main.csv','refs/ucdc/main.csv','nbr/roske/r/data/finds.csv','cwd/dl/gaia_dr4_200pc_ucd_candidates_with_parallax.csv']:
    L=list(csv.DictReader(open(p))); ks=list(L[0]); a=[k for k in ks if re.match(r'^(ra|ra_j2000.*|ra_deg|raj2000)$',k,re.I)][0]; d=[k for k in ks if re.match(r'^(de|dec|dec_j2000.*|dec_deg|dej2000)$',k,re.I)][0]
    for r in L:
        try: q=(float(r[a]),float(r[d]))
        except Exception: continue
        for i,(u,v) in P.items():
            if abs(q[1]-u[1])<.01 and min(sep(q,u),sep(q,v))<15: H[i].setdefault(p,[]).append(list(r.values())[:3])
CAT={'LSPM':'I/298/lspm_n','Frith13':'J/MNRAS/435/2161','Kirk14':'J/ApJ/783/122','Kirk16':'J/ApJS/224/36','Schneider16':'J/ApJ/817/112','Luhman14':'J/ApJ/787/126','Finch18':'J/AJ/155/176','Sebastian21':'J/A+A/645/A100','Best18':'J/ApJS/234/1','Ahmed19':'J/A+A/623/A127','Winters21':'J/AJ/161/63','Lepine11':'J/AJ/142/138','Cook16':'J/MNRAS/457/2192','Finch14':'J/AJ/148/119','Zhong19':'J/ApJS/244/8','Gaidos14':'J/MNRAS/443/2561','Finch16':'J/AJ/151/160','CNS5':'J/A+A/670/A19/cns5','GCNS':'J/A+A/649/A6/table1c','Smith18VVV':'J/MNRAS/474/1826','Sarro23':'J/A+A/669/A139','Reyle18':'J/A+A/619/L8','DR2':'I/345/gaia2','WDS':'B/wds/wds','UPM':'I/322A/out'}
def g(z):
    n,i=z; a,d=P[i][0]; rs={'DR2':2.5,'WDS':15}.get(n,8)
    for k in range(3):
        try: return n,i,[dict(list(x.items())[:14]) for v in viz(CAT[n],f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={rs}",4).values() for x in v]
        except Exception: pass
    return n,i,'ERR'
with T(8) as ex:
    for n,i,v in ex.map(g,[(n,i) for n in CAT for i in R]):
        if v: H[i][n]=v
for i in R:
    a,d=P[i][0]; s=tap(f"select top 12 oid,main_id,otype,sp_type,plx_value,pmra,pmdec,nbref,ra,dec from basic where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0125))=1")
    H[i]['SIMBAD']=[(z.get('main_id'),z.get('otype'),z.get('sp_type'),z.get('plx_value'),z.get('pmra'),z.get('pmdec'),z.get('nbref'),round(math.hypot((F(z,'ra')-a)*math.cos(math.radians(d)),F(z,'dec')-d)*3600)) for z in s]
    h=[]
    for q in [i]: h+=subprocess.run(['git','-C','../skydex','grep','-l',q,'upstream/main'],capture_output=True,text=True).stdout.split()
    H[i]['skydex']=h
    o=subprocess.run(['gh','search','code',i,'--limit','8','--json','repository,path'],capture_output=True,text=True); H[i]['github']=o.stdout[:600] or o.stderr[:80]; time.sleep(6.5)
json.dump({'row':R,'hit':H},open(out,'w'))
for i,r in R.items():
    p=F(r,'parallax'); print('\n##',i,f"{F(r,'ra'):.5f} {F(r,'dec'):+.5f} {1000/p:.1f}pc G{F(r,'phot_g_mean_mag'):.1f} pm {F(r,'pmra'):.0f},{F(r,'pmdec'):.0f}")
    for k,v in H[i].items():
        if v=='ERR': print('  ',k,'ERR')
        elif v and v!='[]\n': print('  ',k,str(v)[:420])
