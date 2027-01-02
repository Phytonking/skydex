"""HD 319866: how early or late the eclipses come, block by block (2 orbits), from the whole TESS light curve. One smooth curve of brightness against phase for all blocks of a sector; every block has its own level, slope, bend and shift in time."""
import numpy as np,sys,pickle
from lc import raw,P
T0=58639.72544-56999.5
NH=30
def har(ph,d=False):
    k=np.arange(1,NH+1);a=2*np.pi*np.outer(ph,k);return np.c_[np.ones(len(ph)),np.cos(a),np.sin(a)] if not d else np.c_[np.zeros(len(ph)),-2*np.pi*k*np.sin(a),2*np.pi*k*np.cos(a)]
def blocks(t,n=2):
    E=np.floor((t-T0)/P/n+.25/n).astype(int);o=[]
    for e in np.unique(E):
        k=np.where(E==e)[0]
        if np.ptp(t[k])>.75*n*P and len(k)>.7*n*P/np.median(np.diff(t)):o.append(k)
    return o
def run(s,rad,n=2,clean=True):
    t,f,b=raw(s,rad);f=f/np.median(f);B=blocks(t,n);use=np.concatenate(B);sh=np.zeros(len(B));ok=np.ones(len(t),bool);tr=np.ones(len(t))
    for it in range(14):
        ph=(t-T0)/P;
        for j,k in enumerate(B):ph[k]-=sh[j]/P/1440
        g=use[ok[use]];A=har(ph[g])*tr[g,None];c=np.linalg.solve(A.T@A+1e-9*len(g)*np.eye(A.shape[1]),A.T@f[g]);T=har(ph)@c;dT=-har(ph,True)@c/P/1440
        for j,k in enumerate(B):
            u=(t[k]-t[k].mean())/P;z=ok[k];X=np.c_[T[k],u*T[k],u*u*T[k],dT[k]*tr[k]];q=np.linalg.lstsq(X[z],f[k][z],rcond=None)[0];tr[k]=q[0]+q[1]*u+q[2]*u*u;sh[j]+=q[3]/q[0]
        r=f-T*tr;sd=1.48*np.median(abs(r[use]));ok=(abs(r)<5*sd) if clean else ok
    E=[]
    for j,k in enumerate(B):z=ok[k];u=(t[k]-t[k].mean())/P;X=np.c_[T[k],u*T[k],u*u*T[k],dT[k]*tr[k]][z];E.append(np.linalg.inv(X.T@X)[3,3]**.5*r[k][z].std())
    # absolute place: the middle of the main eclipse of the mean curve, from its even and odd part
    x=np.linspace(-.12,.12,481);from scipy.optimize import minimize_scalar
    def mid(c0):
        f0=lambda d:((har(c0+d+x)@c-har(c0+d-x)@c)**2).sum();return minimize_scalar(f0,bounds=(-.02,.02),method='bounded').x*P*1440
    return s,rad,np.array([t[k].mean() for k in B]),sh,np.array(E),sd,mid(0),mid(.5),c
if __name__=='__main__':
    O=[]
    for s in(12,39,66,91,92,93):
        for rad in(1.5,2.5):
            o=run(s,rad);O.append(o);print('sector %d aperture %.1f scatter %.5f | middle of the mean eclipse late by %+.2f (main) %+.2f (second) min | blocks, late against their mean (min):'%(s,rad,o[5],o[6],o[7]),' '.join('%.1f:%+.2f'%(a,b) for a,b in zip(o[2],o[3])),'| formal error %.3f'%o[4].mean())
    pickle.dump(O,open('times.pkl','wb'))
