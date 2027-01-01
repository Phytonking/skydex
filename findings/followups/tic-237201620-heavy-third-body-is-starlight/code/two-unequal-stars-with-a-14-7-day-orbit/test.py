"""Rival models, eclipse-phase scan of the pair's lines, gains of each star."""
from joint import *
import fit,joint
x=np.load('joint.npy');T0=TT()
def val(f,z0,S):
    r=minimize(lambda z:f(z0+z*S)/SC0,np.zeros(len(z0)),method='BFGS',options=dict(maxiter=60,gtol=.05));return r.fun
def sub(idx,k3=None):
    def f(y):
        z=x.copy();z[:7]=y[:7];z[9]=y[7]
        if k3 is not None:z[6]=k3
        v=vel(z);return solve([v[i] for i in idx],[T0[i] for i in idx])[0]
    return f
def job(a):
    n,idx,k3=a;return n,val(sub(idx,k3),np.r_[x[:7],x[9]],np.r_[SS[:7],SS[9]])
if __name__=='__main__':
    J=[('all four',(0,1,2,3),None),('no A (weak star)',(1,2,3),None),('no B (strong star)',(0,2,3),None),('no pair',(0,1),None),('pair: larger star only',(0,1,2),None),('pair: smaller star only',(0,1,3),None),('lines move with the eclipsing pair, K3=-17.9',(0,1,2,3),-17.9),('K3=0',(0,1,2,3),0.),('K3=12.2',(0,1,2,3),12.2)]
    with Pool(9) as p:
        for n,c in p.map(job,J,chunksize=1):print('%-46s %.1f'%(n,c))
    b=solve(vel(x)[:2],T0[:2])[0];o=[]
    for d in np.arange(0,1,.05):
        joint.ph=ph+d;o.append(round((b-solve(vel(x),T0)[0])/SC0,1))
    print('gain of the pair lines by eclipse phase offset 0,.05..',o)
