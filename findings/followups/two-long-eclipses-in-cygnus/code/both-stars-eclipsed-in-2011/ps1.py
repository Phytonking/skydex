"""Star one in Pan-STARRS z, May 2011: two readings, three ways of measuring, against the stars around it."""
import pandas as pd,numpy as np
p=pd.read_csv('d/a.ps1f');p=p[p.filterID==4].sort_values('obsTime')
for c in('psfFlux','apFlux','kronFlux'):p[c]/=p[c].median()
print(p[['obsTime','psfFlux','apFlux','kronFlux','psfQf','psfQfPerfect']].round(3).to_string(index=False))
n=pd.read_csv('d/a.near');n=n[(n.filterID==4)&(n.psfQfPerfect>.9)&(n.psfFlux>0)].copy();n['r']=n.psfFlux/n.groupby('objID').psfFlux.transform('median');n['mag']=-2.5*np.log10(n.groupby('objID').psfFlux.transform('median')/3631);c=n.groupby('objID').psfFlux.transform('size')
raw=pd.read_csv('d/a.ps1f');raw=raw[(raw.filterID==4)].psfFlux.to_numpy();me=n[[bool((abs(raw/v-1)<1e-6).any()) for v in n.psfFlux]].objID.unique();q=n[(c>=5)&(n.mag<17)];o=q[~q.objID.isin(me)];a=o[np.floor(o.obsTime)==55696].r;print('neighbours within 0.02 degrees: %d stars; night of 2011: %d readings, middle %.3f, lowest %.3f; all nights: %d readings, lowest %.3f; readings of the star itself that night %s'%(o.objID.nunique(),len(a),a.median(),a.min(),len(o),o.r.min(),q[(q.objID.isin(me))&(np.floor(q.obsTime)==55696)].r.round(3).tolist()))
