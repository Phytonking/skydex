"""Blind: the whole search in one half of the data, then the other half is folded with that answer, nothing fitted"""
import numpy as np, ev
from multiprocessing import Pool
from coh import search,refine,z2
with Pool(9) as p:
    for n,F,E in (('igr',200.844,(500,2500)),('axj',176.870,(500,5000))):
        t=ev.load(n,*E); m=(t[0]+t[-1])/2; H=(t[t<m],t[t>=m])
        for lab,u,v in (('first half',H[0],H[1]),('second half',H[1],H[0])):
            s=search(u,F,p); r=refine(u,(*s,F)); Z=z2(v,*r[1:],u[0]); w=max(z2(v,r[1]+d/(t[-1]-t[0]),r[2],r[3],r[4],u[0]) for d in np.arange(-1.5,1.51,.1)); print(n,'search in the',lab,': %d photons, Z2 %.1f, P %.1f s, size %.2f light-ms | other half, nothing fitted: Z2 %.1f; frequency free within 1.5/span: %.1f'%(len(u),r[0],r[2],r[3]/2/np.pi/r[1]*1e3,Z,w),flush=True)
