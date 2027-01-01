"""how often does a Euclid T or L dwarf match the motion of a star it is NOT beside? every dwarf with old VISTA positions against every nearby star's motion"""
import json,csv,numpy as np
P,O=json.load(open('tdw/m.json')); f=lambda x,k:float(x[k]) if x.get(k) not in(None,'') else np.nan
H=list(csv.DictReader(open('bd/host.csv'))); pm=np.array([[float(h['pmra']),float(h['pmdec'])] for h in H]); D={p['e']:p for p in P}; off=np.array([-110,-35.]); M=[]
for e,p in D.items():
    c=np.cos(np.radians(p['dec'])); L=[]
    for y in O[e].get('vhs') or []:
        t=np.nanmean([f(y,k) for k in('JMJD','KsMJD','HMJD','YMJD')]); q=(np.array([(f(y,'RAJ2000')-p['ra'])*c*3.6e6,(f(y,'DEJ2000')-p['dec'])*3.6e6])-off); w=q/(2000+(t-51544.5)/365.25-2024.6)
        if np.isfinite(w).all(): L.append(w)
    if L: M.append(L)
print('dwarfs with VISTA positions',len(M))
for n,w,tol in(('T6',(-147.5,-97.2),15),('T3',(110.9,-88.7),15),('L4',(-7.,-69.3),15)):
    k=sum(any(np.hypot(*(x-np.array(w)))<tol for x in L) for L in M); print(n,'dwarfs (incl. itself) within',tol,'mas/yr of this motion:',k)
S=pm[np.hypot(*pm.T)>100]; r=np.mean([np.mean([any(np.hypot(*(x-s))<15 for x in L) for L in M]) for s in S[::20]]); S2=pm[(np.hypot(*pm.T)>60)&(np.hypot(*pm.T)<80)]; r2=np.mean([np.mean([any(np.hypot(*(x-s))<15 for x in L) for L in M]) for s in S2[::20]])
print('chance per pair, pm>100:',r,' pm 60-80:',r2)
re=[p for p in P if p['sh']==0]; print('real pairs pm>100',sum(np.hypot(*p['pm'])>100 for p in re),'pm 60-80',sum(60<np.hypot(*p['pm'])<80 for p in re),'all',len(re), 'unique dwarfs',len({p['e'] for p in re}))
