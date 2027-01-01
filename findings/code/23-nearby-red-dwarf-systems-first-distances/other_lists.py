import json,math,csv,sys,re,os,subprocess,urllib.parse; sys.path[:0]=['run']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
X=json.load(open('nbr/x.json')); bad=set('4077147140642593536 3856745327454049920 6845097122909752576 82059718174148608 4052879063621518464 651433396481840128 937011127815636992 4098705333732705152 5833676648846799616 5323046578206073856 2027883793984421376 2019054543820055424 4314052726222254208 4322007864706271104 2626976893597820416 2124276191652607744'.split())
K={i:x for i,x in X.items() if i not in bad}; print(len(K)); json.dump(list(K),open('nbr/keep.json','w'))
def j(r,ep=2000): dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; return F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d)),d
sep=lambda a,b:math.hypot((a[0]-b[0])*math.cos(math.radians(b[1])),a[1]-b[1])*3600
P={i:(j(x['sys'][0]),j(x['sys'][0],2016)) for i,x in K.items()}
for f in('bd/ucs/main.csv','refs/ucdc/main.csv','refs/eroske/*.csv'):
    import glob
    for p in glob.glob(f):
        R=list(csv.DictReader(open(p))); 
        if not R: continue
        ks=list(R[0]); a=[k for k in ks if re.match(r'^(ra|RA|ra_j2000.*|ra_deg|raj2000)$',k,re.I)]; d=[k for k in ks if re.match(r'^(de|dec|dec_j2000.*|dec_deg|dej2000)$',k,re.I)]
        if not a: print(p,len(R),'no ra col',ks[:8]); continue
        h=[]
        for r in R:
            try: q=(float(r[a[0]]),float(r[d[0]]))
            except Exception: continue
            for i,(u,v) in P.items():
                if abs(q[1]-u[1])<.01 and min(sep(q,u),sep(q,v))<15: h.append((i,list(r.values())[:3]))
        print(p,len(R),a[0],h)
CAT={'Frith13':'J/MNRAS/435/2161','Kirk14':'J/ApJ/783/122','Kirk16':'J/ApJS/224/36','Schneider16':'J/ApJ/817/112','Luhman14':'J/ApJ/787/126','Finch18':'J/AJ/155/176','Sebastian21':'J/A+A/645/A100','Best18':'J/ApJS/234/1','Ahmed19':'J/A+A/623/A127','Winters21':'J/AJ/161/63','Lepine11':'J/AJ/142/138','Cook16':'J/MNRAS/457/2192','Finch14':'J/AJ/148/119','Bianchi':'J/ApJ/804/96','Zhong19':'J/ApJS/244/8','Gaidos14':'J/MNRAS/443/2561','Finch16':'J/AJ/151/160'}
def g(z):
    n,i=z; a,d=P[i][0]
    for k in range(2):
        try: return n,i,[list(x.items())[:6] for v in viz(CAT[n],f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=6",3).values() for x in v]
        except Exception: pass
    return n,i,'ERR'
H={n:[] for n in CAT}; E={n:0 for n in CAT}
with T(8) as ex:
    for n,i,v in ex.map(g,[(n,i) for n in CAT for i in K]):
        if v=='ERR': E[n]+=1
        elif v: H[n].append((i,v[0]))
for n in CAT: print(n,'hits',H[n],'err',E[n],flush=True)
