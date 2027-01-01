import json,glob,os,sys,csv,numpy as np; sys.path.insert(0,'byw'); from rest_cell import cell; from scipy.spatial import cKDTree
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
B=json.load(open('ucsx/b.json')); H={}
for f in glob.glob('byw/h/*.json')+glob.glob('byw/r/*.json')+glob.glob('ucsx/r/*.json'):
    for h in json.load(open(f)): H[h['source_id']]=h
H=list(H.values()); g=lambda k:np.array([float(h[k]) for h in H]); a,d,p,pa,pd,pe,G=(g(k) for k in('ra','dec','parallax','pmra','pmdec','parallax_error','phot_g_mean_mag')); K=cKDTree(V(a,d)); print(len(H),'stars')
known=[]
for fn in('finds','taken','dead'):
    for r in csv.DictReader(open(f'refs/eroske/{fn}.csv')):
        try: known.append((float(r['ra_deg']),float(r['dec_deg']),'ROSKE '+r['name']))
        except Exception: pass
SH=[(0,0)]+[(x,y) for x in(-4,-2,0,2,4) for y in(-3,-1.5,0,1.5,3) if (x,y)!=(0,0)]; cov=0; P=[]
for b in B:
    c=np.cos(np.radians(b['dec'])); pb=np.array(b['pm'])[[0,2]]; e=np.array(b['pm'])[[1,3]]; D0=b['D'][0]
    for x,y in SH:
        D=b['dec']+y; A=b['ra']+x/c
        if abs(D)>89 or ((x,y)!=(0,0) and not os.path.exists(cell(A%360,D))): continue
        cov+=(x,y)!=(0,0)
        for j in K.query_ball_point(V(A,D)[0],np.radians(min(1.2,60000/max(D0,5)/3600*1.1))):
            s=np.hypot(((a[j]-A+180)%360-180)*np.cos(np.radians(D)),d[j]-D)*3600; au=s*1000/p[j]; m=np.hypot(pa[j],pd[j])
            if au>60000 or s<2 or H[j]['source_id']==b['gid'] or (b['G']==b['G'] and G[j]>b['G']-.0): continue
            dp=pb-(pa[j],pd[j]); q=max(2,.05*m); sg=np.hypot(*(dp/np.hypot(e,q)))
            if sg>3 or np.hypot(*dp)>.2*m: continue
            di=1000/p[j]
            if b['plx']: dd=abs(D0-di)/np.hypot(np.hypot(b['de'],di*pe[j]/p[j]),.03*di); 
            else: dd=abs(np.log(D0/di))/np.log(1.35)*3
            if dd>3: continue
            P.append(dict(n=b['n'],t=b['t'],D=D0,De=b['de'],plx=b['plx'],sh=(x,y),host=H[j]['source_id'],G=G[j],d=di,sep=s,au=au,sg=sg,f=np.hypot(*dp)/m,m=m,pmh=(pa[j],pd[j]),pmb=b['pm'],flag=b['flag'],mult=b['mult'],age=b['age'],ra=b['ra'],dec=b['dec'],bG=b['G'],ban=b['ban'],ruwe=H[j]['ruwe']))
n=cov/len(B); print('control copies',n); prev=0
for u in(1000,3000,10000,20000,40000,60000):
    for pl in(1,0):
        q=[x for x in P if prev<x['au']<=u and x['plx']==bool(pl)]; R=[x for x in q if x['sh']==(0,0)]; print(f'{prev}-{u} plx{pl}: dwarfs {len({x["n"] for x in R})}, listed companion {len({x["n"] for x in R if x["flag"]!="N"})}, chance {sum(x["sh"]!=(0,0) for x in q)/n:.2f}')
    prev=u
R=[x for x in P if x['sh']==(0,0)]; json.dump(R,open('ucsx/m.json','w'),default=float)
print('flagged dwarfs within reach recovered',len({x['n'] for x in R if x['flag']!='N'}),'of',sum(b['flag']!='N' for b in B))
for x in sorted([x for x in R if x['flag']=='N'],key=lambda x:x['au']):
    k=[q[2] for q in known if np.hypot((x['ra']-q[0])*np.cos(np.radians(x['dec'])),x['dec']-q[1])*3600<60]
    print(f"{x['n']} {x['t']} D{x['D']:.1f}±{x['De']:.1f}{'p' if x['plx'] else 'f'} | {x['host']} G{x['G']:.1f} {x['d']:.1f}pc {x['sep']:.0f}\" {x['au']:.0f}au | sg{x['sg']:.1f} f{x['f']:.2f} star ({x['pmh'][0]:.0f},{x['pmh'][1]:.0f}) dwarf ({x['pmb'][0]:.0f}±{x['pmb'][1]:.0f},{x['pmb'][2]:.0f}±{x['pmb'][3]:.0f}) ru{str(x['ruwe'])[:4]} {x['age']} mult:{x['mult'][:20]} {k}")
