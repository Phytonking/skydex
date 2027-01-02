"""Highest tilt of the wide orbit under other error treatments."""
import joint,astro
from joint import *
def up(a):
    nm,fl,k,drop,asx=a;joint.FL=fl;joint.AS=asx
    if drop:
        o=astro.best(np.radians(25))[1];r=abs(astro.res(o,np.radians(25)));m=np.argsort(-r)[:drop];astro.KEEP[m]=False;joint.BASE=np.delete(astro.BASE,m,0);joint.SIG=np.delete(astro.SIG,m);joint.YA=np.delete(astro.Y,m);kp=np.setdiff1d(np.arange(len(astro.T)),m);astro.T,astro.S,astro.C,astro.Y,astro.SIG,astro.BASE,astro.KEEP=[x[kp] for x in(astro.T,astro.S,astro.C,astro.Y,astro.SIG,astro.BASE,astro.KEEP)]
    T_=times(None if nm!='without ZTF and Gaia times' else ['TESS']);g=np.arange(8,46,2.);c=np.array([(lambda r:r[3]+r[4])(both((i,k,T_,1.))) for i in g]);j=c.argmin();d=c-c[j];hi=np.interp(9,d[j:],g[j:]);lo=np.interp(-9,-d[:j+1],g[:j+1]);return nm,g[j],lo,hi,c[j]
if __name__=='__main__':
    J=[('main',.3,1.,0,1.68),('TESS errors 0.6 min',.6,1.,0,1.68),('TESS errors 1.0 min',1.,1.,0,1.68),('without worst pass',.3,1.,1,1.3),('without 3 worst passes',.3,1.,3,1.2),('without ZTF and Gaia times',.3,1.,0,1.68),('third star gives light, k 1.3',.3,1.3,0,1.68),('k 1.6',.3,1.6,0,1.68)]
    with Pool(4,maxtasksperchild=1) as p:
        for r in p.imap(up,J,1):print('%-32s best tilt %d, 3-sigma range %.1f to %.1f, misfit %.1f'%r,flush=True)
