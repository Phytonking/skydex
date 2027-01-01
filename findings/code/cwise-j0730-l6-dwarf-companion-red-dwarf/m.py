import re,json,csv,numpy as np
from scipy.spatial import cKDTree
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
B=[]; bad=0
for l in open('bd/ucs/s1/Table1.mrt'):
    m=re.match(r'J(\d\d)(\d\d)([\d.]{5})([+-])(\d\d)(\d\d)([\d.]{4})',l)
    if not m: continue
    t=l.rstrip('\n').split('\t'); f=t[1].split()
    try: pm=[float(x) for x in f[:4]]
    except: bad+=1; continue
    nums=lambda s:float(s) if re.fullmatch(r'\s*\d+\s*',s or '') else np.nan
    k=[i for i,x in enumerate(t) if re.fullmatch(r'\s*[MLTY]\d.*',x)]; i=k[-1] if k else None
    tail=[nums(x) for x in t[i+1:]] if i else []
    tail=[x for x in tail if x==x]
    ra=15*(int(m[1])+int(m[2])/60+float(m[3])/3600); de=(int(m[5])+int(m[6])/60+float(m[7])/3600)*(-1 if m[4]=='-' else 1)
    B.append(dict(n=m[0],ra=ra,dec=de,pm=pm,src=f[4] if len(f)>4 else '',t=t[i].strip() if i else '',D=tail))
print(len(B),'dwarfs; no motion',bad,'; no distance',sum(not b['D'] for b in B)); print(B[0],B[1000])
json.dump(B,open('byw/b.json','w'))
import sys,glob,os
if len(sys.argv)>1: sys.exit()
from rest_cell import cell
H={}
for f in glob.glob('byw/h/*.json')+glob.glob('byw/r/*.json'):
    for h in json.load(open(f)): H[h['source_id']]=h
H=list(H.values()); cov={}; g=lambda k:np.array([float(h[k]) for h in H]); a,d,p,pa,pd=g('ra'),g('dec'),g('parallax'),g('pmra'),g('pmdec'); K=cKDTree(V(a,d)); print(len(H),'hosts')
comp=set(re.findall(r'CWISE (J\d{6}\.\d\d-{0,2}[+]?-*\d{6}\.\d)',open('bd/ucs/s1/main.tex').read().replace('--','-').replace('$-$','-')))
P=[]; SH=[(0,0)]+[(x,y) for x in(-4,-2,0,2,4) for y in(-3,-1.5,0,1.5,3) if (x,y)!=(0,0)]
for b in B:
    c=np.cos(np.radians(b['dec'])); pb=np.array([b['pm'][0],b['pm'][2]]); e=np.array([b['pm'][1],b['pm'][3]])
    for x,y in SH:
        D=b['dec']+y
        if abs(D)>89: continue
        A=b['ra']+x/c
        if (x,y)!=(0,0):
            if not os.path.exists(cell(A%360,D)): continue
        cov[(x,y)]=cov.get((x,y),0)+1
        for j in K.query_ball_point(V(A,D)[0],np.radians(30000*7/1e6*1000/3600) if 0 else np.radians(0.6)):
            s=np.hypot(((a[j]-A+180)%360-180)*np.cos(np.radians(D)),d[j]-D)*3600; au=s*1000/p[j]
            if au>30000 or s<1.5: continue
            dp=pb-(pa[j],pd[j]); sg=np.hypot(*(dp/np.hypot(e,3))); m=np.hypot(pa[j],pd[j])
            if sg>2.5 or np.hypot(*dp)>.3*m: continue
            di=1000/p[j]; r=[q/di for q in b['D']]
            if not r or min(abs(np.log(q)) for q in r)>np.log(1.35): continue
            P.append(dict(n=b['n'],t=b['t'],D=b['D'],sh=(x,y),host=H[j]['source_id'],G=float(H[j]['phot_g_mean_mag']),d=round(di,1),sep=round(float(s),1),au=round(float(au)),sg=round(float(sg),2),f=round(float(np.hypot(*dp)/m),2),pmh=(round(pa[j],1),round(pd[j],1)),pmb=b['pm'],ruwe=H[j]['ruwe'],known=b['n'] in comp,ra=b['ra'],dec=b['dec']))
n=sum(v for k,v in cov.items() if k!=(0,0))/len(B); print('effective control copies',round(n,1)); prev=0
for u in(1000,3000,6000,10000,15000,20000,30000):
    q=[x for x in P if prev<x['au']<=u]; R=[x for x in q if x['sh']==(0,0)]; print(f'{prev}-{u} au: real pairs {len(R)} (dwarfs {len({x["n"] for x in R})}), in paper {len({x["n"] for x in R if x["known"]})}, chance {sum(x["sh"]!=(0,0) for x in q)/n:.2f}'); prev=u
json.dump([x for x in P if x['sh']==(0,0)],open('byw/m.json','w'),default=float)
for x in sorted([x for x in P if x['sh']==(0,0)],key=lambda x:x['au']): print(x['n'],x['t'],x['D'],x['host'],'G%.1f'%x['G'],x['d'],'pc',x['sep'],'"',x['au'],'sg',x['sg'],'f',x['f'],x['pmh'],x['pmb'],'KNOWN' if x['known'] else '')
