"""The clock from 1890 to 2026 against one steady period and one steady period change."""
import numpy as np,pandas as pd
from seas import P0,T0
o=pd.read_csv('c_old.csv');s=pd.read_csv('c_seas.csv');m=pd.read_csv('entry/archive_test.csv')
h=P0*720;o['y']=(o.shift_min+h/2)%h-h/2
n=m.halfcycle/2;m['y']=(m.btjd_tdb-T0-P0*n)*1440
q=pd.concat([pd.DataFrame(dict(s=o.survey,t=o.btjd,y=o.y,e=np.hypot(o.err_min,2))),pd.DataFrame(dict(s='minima',t=m.btjd_tdb,y=m.y,e=np.hypot(m.err_min,2)))]+[pd.DataFrame(dict(s=s.survey,t=s.btjd,y=s.shift_min,e=np.hypot(s.err_min,2)))],ignore_index=True).sort_values('t');q['year']=2014.94+q.t/365.25;q.to_csv('c_long.csv',index=False,float_format='%.3f')
for lab,k in(('1890-2026',q.t>-1e9),('1995-2026',q.t>-8000),('1995-2022',(q.t>-8000)&(q.t<2900))):
    d=q[k]
    for dg in(1,2,3):
        x=(d.t-2000)/P0/1e4;c=np.polyfit(x,d.y,dg,w=1/d.e);r=(d.y-np.polyval(c,x))/d.e;print(lab,'order',dg,'chi2 %.0f of %d'%((r*r).sum(),len(d)),'worst %.0f min'%abs(r*d.e).max(),'period change %.2e d per cycle'%(2*c[-3]/1440/1e8) if dg==2 else '')
print('average period between dates, seconds against today\'s .51579012 d')
for a,b in((1888,1949),(1949,1990),(1983,2000),(1995,2009),(2003,2014.9),(2015,2023.5),(2023.5,2027)):
    d=q[(q.year>a)&(q.year<b)]
    if len(d)<3:continue
    x=d.t/P0;c,V=np.polyfit(x,d.y*60,1,w=1/(d.e*60),cov='unscaled');print('  %.0f-%.0f: %+.4f +- %.4f s (%d points)'%(a,b,c[0],V[0,0]**.5,len(d)))
