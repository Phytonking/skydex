import json,os,csv,numpy as np
from scipy.spatial import cKDTree
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
A=[];tot=[]
for nm in 'Hyades ComaBer Pleiades Praesepe AlphaPer IC2602 IC2391 Blanco1 NGC2451A'.split():
    p='clu/mem.json' if nm=='Hyades' else f'clu/m_{nm}.json'
    if not os.path.exists(p): continue
    M=[m for m in json.load(open(p)) if nm!='Hyades' or m['D']<10]
    L=open(f'clu/hunt_{nm}.tsv').read().split('\n'); h=L[0].split('\t'); H=[dict(zip(h,l.split('\t'))) for l in L[3:]]
    hp=V(np.array([float(r['RA_ICRS']) for r in H]),np.array([float(r['DE_ICRS']) for r in H])); TH=cKDTree(hp)
    # DR4 positions are epoch 2017.5, DR3 2016.0
    d=np.array([F(m,'dec')-1.5*F(m,'pmdec')/3.6e6 for m in M]); a=np.array([F(m,'ra')-1.5*F(m,'pmra')/3.6e6/np.cos(np.radians(F(m,'dec'))) for m in M]); X=V(a,d); T=cKDTree(X)
    used=set(); S=[]
    for i in np.argsort([F(m,'phot_g_mean_mag') for m in M]):
        if i in used: continue
        g=[j for j in T.query_ball_point(X[i],np.radians(3/3600)) if j not in used]; used|=set(g); m=M[i]; dd=np.degrees(TH.query(X[i])[0])*3600
        S.append(dict(cl=nm,id=m['source_id'],ra=F(m,'ra'),dec=F(m,'dec'),G=F(m,'phot_g_mean_mag'),inH=bool(dd<3),dd=float(dd),dbl=any(M[j]['nss'] for j in g) or len(g)>1,nss=sorted({t for j in g for t in M[j]['nss']}),n=len(g),st=M[i]['st'],ruwe=F(m,'ruwe'),ddv=m['ddv'],plx=F(m,'parallax'),eplx=F(m,'parallax_error'),pmra=F(m,'pmra'),pmdec=F(m,'pmdec')))
    c=np.median(X,0); 
    for s in S: s['r']=float(np.degrees(np.linalg.norm(V(np.array([s['ra']]),np.array([s['dec']]))[0]-c)))
    A+=S; B=[s for s in S if s['G']<17]; k=[s for s in B if s['inH']]; q=[s for s in B if not s['inH']]
    print(f"{nm:9} G<17 systems {len(B)} listed {len(k)} doubles {sum(s['dbl'] for s in k)} ({100*np.mean([s['dbl'] for s in k]):.0f}%) | missing {len(q)} doubles {sum(s['dbl'] for s in q)} | all {100*np.mean([s['dbl'] for s in B]):.0f}%  missing medians r {np.median([s['r'] for s in q]) if q else 0:.1f} vs {np.median([s['r'] for s in k]):.1f} deg; G {np.median([s['G'] for s in q]) if q else 0:.1f}/{np.median([s['G'] for s in k]):.1f}")
json.dump(A,open('clu/sys.json','w')); B=[s for s in A if s['G']<17]; k=[s for s in B if s['inH']]; q=[s for s in B if not s['inH']]
print('ALL',len(B),len(k),np.mean([s['dbl'] for s in k]),len(q),np.mean([s['dbl'] for s in q]),np.mean([s['dbl'] for s in B]))
from collections import Counter
print(Counter((s['st'],s['dbl']) for s in q)); print('ruwe>1.4 among missing non-doubles',sum(s['ruwe']>1.4 for s in q if not s['dbl']))
