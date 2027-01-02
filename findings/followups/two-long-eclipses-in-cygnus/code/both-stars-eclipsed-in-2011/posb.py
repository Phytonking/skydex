"""Gaia positions with the orbit period fixed. Free: eccentricity, moment of closest approach, and four shape numbers (linear)."""
import sys,numpy as np,shutil
from ap import load,base
K=sys.argv[1] if len(sys.argv)>1 else 'b';shutil.copy(f'd/{K}.EPOCH_ASTROMETRY',f'd/EPOCH_ASTROMETRY_{K}.csv');D=load(K);t=(D[:,0]+7.5)*365.25-1802.5;y=D[:,3];e=np.hypot(D[:,4],.06);s,c=np.sin(D[:,1]),np.cos(D[:,1]);X0=base(D)
def lsq(X):
    w=1/e
    for _ in range(6):p=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0];r=(y-X@p)/e;w=1/e/np.sqrt(1+(r/3)**2)
    return np.minimum(r*r,16).sum(),p
def kep(t,P,ec,tp):
    M=2*np.pi*(t-tp)/P;E=M+ec*np.sin(M)
    for _ in range(30):E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return np.cos(E)-ec,np.sqrt(1-ec*ec)*np.sin(E)
def best(P):
    o=(9e9,)
    for ec in(0,.2,.4,.6,.75,.85):
        for tp in np.linspace(0,P,1 if ec==0 else 24,endpoint=False):
            x,z=kep(t,P,ec,tp);c2,p=lsq(np.column_stack([X0,s*x,c*x,s*z,c*z]));o=min(o,(c2,ec,tp,*p[5:]))
    return o
if __name__=='__main__':
    print('passes',len(t),'span %.0f d'%(t.max()-t.min()),'misfit without orbit %.1f'%lsq(X0)[0])
    for P in((439.1,585.5,702.5,800,878.1,950,1054,1200,1756.2) if K=='b' else (405,486,607,810,1215,1800,2431,3500)):b=best(P);print('P %.1f: misfit %.1f e %.2f'%(P,b[0],b[1]),'shape numbers (mas)',np.round(b[3:],3))
    R=np.random.default_rng(1);Y=y.copy();p0=lsq(X0)[1];r=y-X0@p0;g=[]
    for _ in range(8):y=X0@p0+R.permutation(r);g.append(lsq(X0)[0]-best(878.1 if K=='b' else 2431)[0])
    print('gain at the eclipse period when the left-overs are shuffled',np.round(g,1))
