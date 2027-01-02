"""When the two stars differ most in speed: the next dates for spectra."""
import numpy as np
from sb2 import shapes,geo
from astropy.time import Time
t=np.arange(4380,4780,.25);G=np.array([geo(q,t) for q in shapes()]);g=np.median(G,0)*66.35
for m in range(0,len(t),40):print(Time(t[m]+2457000,format='jd').iso[:10],'%.0f km/s'%g[m])
i=np.flatnonzero((np.diff(np.sign(np.diff(g)))!=0))+1
for j in i:print('largest',Time(t[j]+2457000,format='jd').iso[:10],'%.0f km/s'%g[j])
k=np.flatnonzero(g>75);print('above 75 km/s:',[Time(t[x]+2457000,format='jd').iso[:10] for x in (k[0],k[k<800].max())])
