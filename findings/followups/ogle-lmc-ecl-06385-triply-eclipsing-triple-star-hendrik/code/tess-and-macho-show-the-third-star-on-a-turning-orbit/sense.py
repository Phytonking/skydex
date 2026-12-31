"""Does the orbit turn forwards or backwards? Best fit for each sign"""
import numpy as np,orb
from multiprocessing import Pool
def f(a): c,q,k=orb.fit((a[0],'turn',a[1])); return c,q
if __name__=='__main__':
    with Pool(9) as p:
        for inn in (0,1):
            R=p.map(f,[(i,inn) for i in range(1000,1400)],chunksize=4)
            for s in (1,-1):
                r=min([x for x in R if x[1][4]*s>.3],key=lambda x:x[0]); q=r[1]; print('inner' if inn else 'clock','forwards' if s>0 else 'backwards','2lnL %.1f P %.3f e %.3f w(2023) %.0f turn %.1f deg/yr scatter %.2f'%(-2*r[0],q[0],q[2],np.degrees(q[3])%360,q[4]*.573,np.exp(q[5])),'K %.2f %.2f ph %.0f'%(q[6],q[7],np.degrees(q[8])%360))
