"""Third star on an oval orbit: for every period, ovalness e and time of closest approach the delay is a sum of light travel (2 terms) and the pull of the third star (3 terms; Borkovits et al. 2015 form). chi2 over a grid."""
import numpy as np,pickle,sys
from multiprocessing import Pool
from ltt import S,J,t,y
SG=np.where(J==1,.22,.75)
def nu(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E,2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),M
def terms(x,P2,e,Tp,kind):
    E,v,M=nu(2*np.pi*(x-Tp)/P2,e);C=[]
    if 'L' in kind:C+=[np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)]
    if 'D' in kind:C+=[v-M+e*np.sin(v)]
    if 'E' in kind:C+=[np.sin(2*v)+e*np.sin(v)+e/3*np.sin(3*v),np.cos(2*v)+e*np.cos(v)+e/3*np.cos(3*v)]
    return np.array(C).T
def base(mode):
    if mode=='free':return np.array([(S==s)&(J==j) for s in np.unique(S) for j in(0,1)],float).T
    if mode=='mfree':return np.c_[np.array([(S==s)&(J==0) for s in np.unique(S)],float).T,J==1,(t-2800)/1000]  # main: own constant per sector; second: one clock
    return np.c_[J==0,J==1,(t-2800)/1000]
ES=np.array([.0,.15,.3,.4,.5,.6,.7,.8])
def row(a):
    P2,mode,kind,yy=a;B=base(mode)/SG[:,None];q,_=np.linalg.qr(B);r=yy/SG;r=r-q@(q.T@r);b=(1e9,)
    for e in ES:
        for f in np.arange(0,1,1/(12 if e<.2 else 30)):
            X=terms(t,P2,e,3793+f*P2,kind)/SG[:,None];X=X-q@(q.T@X);u,s,_=np.linalg.svd(X,full_matrices=False);u=u[:,s>1e-6*s[0]];c=r@r-((u.T@r)**2).sum()
            if c<b[0]:b=(c,P2,e,(3793+f*P2))
    return b
if __name__=='__main__':
    PG=1/np.arange(1/260,1/18,1/14000.);print(len(PG),'periods')
    with Pool(9) as p:
        for mode,kind in(('mfree','L'),('mfree','D'),('mfree','LD'),('free','D')):
            B=base(mode)/SG[:,None];q,_=np.linalg.qr(B);r=y/SG;r=r-q@(q.T@r);c0=r@r
            R=p.map(row,[(x,mode,kind,y) for x in PG],8);R.sort();l=[]
            for z in R:
                if all(abs(1/z[1]-1/w[1])>1/2200 for w in l):l.append(z)
                if len(l)==9:break
            print(mode,kind,'points',len(y),'none %.0f |'%c0,'; '.join('%.1f: P %.2f e %.2f Tp %.1f'%z for z in l),flush=True)
