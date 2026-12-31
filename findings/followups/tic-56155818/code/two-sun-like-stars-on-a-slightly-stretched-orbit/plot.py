"""Folded TESS light near both eclipses (30-minute steps, share of the star) with the orbit; also the wrong-clock control"""
import numpy as np,orb as O,lc as L
q=np.load('d/q.npy'); OFF=5.0072
for n,c in (('a',0),('b',OFF)):
    p=((O.T-q[0]-c+q[1]/2)%q[1]-q[1]/2)*24; y=1+O.Y/q[9]; X=np.arange(-5,5.01,.25); open(f'p_{n}.csv','w').write('x,y\n'+''.join('%.2f,%.4f\n'%(x,np.median(y[np.abs(p-x)<.125])) for x in X))
    x=np.arange(-5,5.01,.1); open(f'm_{n}.csv','w').write('x,y\n'+''.join('%.2f,%.4f\n'%v for v in zip(x,1-O.model(np.r_[q[:8],0,q[9]],q[0]+300*q[1]+c+x/24))))
g=np.random.default_rng(1); r=[np.median(O.y0[np.abs((O.t0-q[0]-c+q[1]/2)%q[1]-q[1]/2)<.06]) for c in np.r_[g.uniform(.4,4.6,100),g.uniform(5.4,9.4,100)]]; print('light at 200 other places of the cycle: scatter %.2f e/s, lowest %.2f e/s; eclipses -10.7 and -9.2'%(np.std(r),min(r)))
b=[]
for P in (O.P0[1]/2,O.P0[1]/3): 
    p=((O.t0-q[0]+P/2)%P-P/2); b.append('%.3f d: %.1f'%(P,np.median(O.y0[np.abs(p)<.04])))
print('centre of the fold with shorter periods',b)
