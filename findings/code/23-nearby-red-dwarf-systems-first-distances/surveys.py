import json,sys,math,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
N=[r for r in json.load(open('nbr/new2.json')) if not r['sim']]
S=[]
for r in sorted(N,key=lambda r:F(r,'phot_g_mean_mag')):
    for s in S:
        if math.hypot((F(r,'ra')-F(s[0],'ra'))*math.cos(math.radians(F(r,'dec'))),F(r,'dec')-F(s[0],'dec'))*3600<5: s.append(r); break
    else: S.append([r])
CAT={'2MASS':('II/246/out',2000,3),'AllWISE':('II/328/allwise',2010.5,3),'CatWISE':('II/365/catwise',2014,3),'PS1':('II/349/ps1',2012,2),'LSPM':('I/298/lspm_n',2000,8),'CNS5':('J/A+A/670/A19/cns5',2016,8),'GF21':('J/MNRAS/508/3877/maincat',2016,3),'GCNS1':('J/A+A/649/A6/table1c',2016,5),'GCNSrej':('J/A+A/649/A6/table1r',2016,3),'DR2':('I/345/gaia2',2015.5,2.5),'WDS':('B/wds/wds',2000,10),'UPM':('I/322A/out',2000,3),'VVVpm':('J/MNRAS/474/1826',2012,3),'Lepine11':('J/AJ/142/138',2000,8),'Cifuentes':('J/A+A/642/A115',2016,8)}
def g(z):
    n,s=z; r=s[0]; c,ep,rs=CAT[n]; dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; a=F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d))
    for k in range(3):
        try: return n,r['source_id'],[dict(list(x.items())) for v in viz(c,f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={rs}",6).values() for x in v]
        except Exception as e: pass
    return n,r['source_id'],'ERR'
X={s[0]['source_id']:{'sys':s} for s in S}
with T(8) as ex:
    for n,i,v in ex.map(g,[(n,s) for s in S for n in CAT]): X[i][n]=v
json.dump(X,open('nbr/x.json','w')); print(len(X),{n:(sum(bool(x[n]) and x[n]!='ERR' for x in X.values()),sum(x[n]=='ERR' for x in X.values())) for n in CAT})
