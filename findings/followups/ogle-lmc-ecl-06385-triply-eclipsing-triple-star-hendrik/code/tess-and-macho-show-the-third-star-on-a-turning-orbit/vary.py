"""The same fit with parts of the data left out"""
import numpy as np,orb
from multiprocessing import Pool
t0,B0,sv=orb.t.copy(),orb.B.copy(),orb.E[orb.E.dtype.names[-1]].copy()
def f(a): orb.t,orb.B=t0[a[1]],B0[a[1]]; return orb.fit((a[0],a[2],a[3]))
if __name__=='__main__':
    no=lambda *x: np.array([min(abs(t-y) for y in x)>1.5 for t in t0])
    with Pool(9) as p:
        for nm,k in (('all',sv>-1),('without sector 88',no(10715.7)),('without sectors 88, 7, 4, 10',no(10715.7,8492.1,8427.2,8573.3)),('ground only',sv<2),('without MACHO',sv>0)):
            for inn in (0,1):
                r=min(p.map(f,[(i,k,'turn',inn) for i in range(90)],chunksize=2),key=lambda r:r[0]); r0=min(p.map(f,[(i,k,'fixed',inn) for i in range(36)],chunksize=2),key=lambda r:r[0]) if not inn else r0; q=r[1]; print(nm,'| inner' if inn else '| clock only',k.sum(),'crossings: P %.3f e %.2f turn %.1f deg/yr scatter %.2f d'%(q[0],q[2],q[4]*.573,np.exp(q[5])),'' if inn else 'gain over an orbit that does not turn: 2lnL +%.0f'%(2*(r0[0]-r[0])),'K %.2f %.2f phase %.0f'%(q[6],q[7],np.degrees(q[8])%360) if inn else '')
