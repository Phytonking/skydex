"""Lowest tilt (90 = edge-on, 180 = face-on, turning the other way) of the wide orbit: positions alone, and with the eclipse times, under several error treatments."""
import joint,astro
from joint import *
def up(a):
    nm,fl,k,drop,use,infl=a;joint.FL=fl
    if drop>=0:
        kp=np.arange(len(astro.T))!=drop;astro.T,astro.S,astro.C,astro.Y,astro.SIG,astro.BASE,astro.KEEP=[x[kp] for x in(astro.T,astro.S,astro.C,astro.Y,astro.SIG,astro.BASE,astro.KEEP)];joint.BASE,joint.SIG,joint.YA=astro.BASE,astro.SIG,astro.Y
    g=np.arange(126,180,4.)
    if use:tt,l,er=times(use);T_=(tt,l,er*infl);c=np.array([(lambda r:r[3]+r[4])(both((i,k,T_,1.))) for i in g])
    else:c=np.array([astro.best(np.radians(i))[0] for i in g])
    j=c.argmin();d=c-c[j];return nm,g[j],np.interp(-9,-d[:j+1],g[:j+1]),c[j]
ALL=['TESS','ZTF','Gaia']
if __name__=='__main__':
    J=[('positions only',.15,1.,-1,None,1),('with all times',.15,1.,-1,ALL,1),('TESS errors + 0.3 min',.3,1.,-1,ALL,1),('TESS errors + 0.6 min',.6,1.,-1,ALL,1),('TESS times only',.15,1.,-1,['TESS'],1),('third star gives light, k 1.3',.15,1.3,-1,ALL,1)]
    K=[('positions without visit %d'%i,.15,1.,i,None,1) for i in range(len(astro.T))]
    with Pool(9,maxtasksperchild=3) as p:
        for r in p.imap(up,J,1):print('%-32s best %d, lowest tilt at 3 sigma %.1f, misfit %.1f'%r,flush=True)
        for n,L in(('positions',K),):r=p.map(up,L,1);m=min(r,key=lambda x:x[2]);print(n,'one visit left out: weakest limit %.1f (%s), strongest %.1f'%(m[2],m[0],max(x[2] for x in r)),flush=True)
