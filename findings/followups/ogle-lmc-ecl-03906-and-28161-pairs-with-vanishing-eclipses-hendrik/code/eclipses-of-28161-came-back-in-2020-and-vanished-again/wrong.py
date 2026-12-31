"""Control for dip2: the same fit at two phases without eclipses"""
import numpy as np,dip2 as d
D=d.D; o=[]
for s in np.unique(D['s']):
    k=(D['s']==s)&(np.abs(D['y']-D['m'])<30)
    for c in (.08,.6): x=d.fit(D['t'][k],(D['y']-D['m'])[k],D['e'][k],c); o.append(x[2] if x else np.nan)
o=np.array(o); print('wrong phases: %d values, median %.1f%%, 90%% between %.1f and %.1f%%, largest %.1f%%'%(np.isfinite(o).sum(),np.nanmedian(o),*np.nanpercentile(o,[5,95]),np.nanmax(o)))
