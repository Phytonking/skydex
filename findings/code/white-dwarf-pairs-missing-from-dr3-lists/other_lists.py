import json,math,sys,subprocess,time,collections; sys.path[:0]=['lib','run']; from viz import viz; from concurrent.futures import ThreadPoolExecutor as T
exec(open('nbr/d.py').read().split("N=json.load")[0])
U=json.load(open('dwd/r.json')); CAT={'Heintz22':'J/ApJ/934/148','GF21':'J/MNRAS/508/3877/maincat','Andrews15':'J/ApJ/815/63/table1','HartLep20':'J/ApJS/247/66','JE18':'J/MNRAS/480/3942','Vincent24':'J/A+A/682/A5','Obrien24':'J/MNRAS/527/8687','DR2':'I/345/gaia2','WDS':'B/wds/wds','NLTT':'I/98A/catalog'}
def pos(r,ep): dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; return F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d)),d
def g(z):
    n,p=z; a,d=pos(p['a'],2000)
    for k in range(4):
        try: return n,p['a']['source_id'],[dict(list(x.items())[:16]) for v in viz(CAT[n],f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={dict(WDS=20).get(n,10)}",6).values() for x in v]
        except Exception: time.sleep(2)
    return n,p['a']['source_id'],'ERR'
H=collections.defaultdict(dict)
with T(8) as ex:
    for c,(n,i,v) in enumerate(ex.map(g,[(n,p) for n in CAT for p in U])):
        H[i][n]=v
        if c%47==46: print(n,sum(bool(H[q].get(n)) and H[q][n]!='ERR' for q in H),sum(H[q].get(n)=='ERR' for q in H),flush=True)
print({n:(sum(bool(H[i][n]) and H[i][n]!='ERR' for i in H),sum(H[i][n]=='ERR' for i in H)) for n in CAT},flush=True)
for p in U:
    i=p['a']['source_id']; a,d=pos(p['a'],2000); s=tap(f"select top 12 main_id,otype,sp_type,plx_value,pmra,pmdec,nbref,ra,dec from basic where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0055))=1")
    H[i]['SIMBAD']=[(z.get('main_id'),z.get('otype'),z.get('sp_type'),z.get('plx_value'),z.get('nbref'),round(math.hypot((F(z,'ra')-a)*math.cos(math.radians(d)),F(z,'dec')-d)*3600,1)) if 'ERR' not in z else 'ERR' for z in s]
json.dump(H,open('dwd/n.json','w')); print('simbad done',flush=True)
for p in U:
    for k in 'af':
        i=p[k]['source_id']; o=subprocess.run(['gh','search','code',i,'--limit','6','--json','repository,path','--jq','.[]|.repository.nameWithOwner+"/"+.path'],capture_output=True,text=True); H[p['a']['source_id']]['gh_'+k]=o.stdout.split('\n')[:6] if not o.stderr else o.stderr[:80]; time.sleep(6.5)
json.dump(H,open('dwd/n.json','w')); print('done')
