"""Star two in ASAS-SN g: the night of November 2025, and how often other nights look as faint."""
import numpy as np
from see import lcs
d=lcs('b');d=d[d.s=='Ag'];o=[]
for c,q in d.groupby('c'):r=q.m/q.e;o.append(q.assign(e=q.e*max(1,1.48*np.median(abs(r-np.median(r))))))
import pandas as pd
d=pd.concat(o);d['n']=np.floor(d.mjd);d['w']=d.e**-2;d['wm']=d.w*d.m;g=d.groupby('n')[['w','wm']].sum();g['m']=g.wm/g.w;g['e']=g.w**-.5
x=g[(g.index>60980)&(g.index<61010)];print('loss of light per night',' '.join('%d: %.2f+-%.2f'%(n,a,b) for n,a,b in zip(x.index,x.m,x.e)))
k=g[g.e<.25];z=k.m/k.e;v=g.loc[60995];print('night 60995: %.1f sigma; %d nights with an error below 0.25, as many sigma or more: %d'%(v.m/v.e,len(k),(z>=v.m/v.e).sum()),'nights',[int(a) for a in k.index[z>=v.m/v.e]])
