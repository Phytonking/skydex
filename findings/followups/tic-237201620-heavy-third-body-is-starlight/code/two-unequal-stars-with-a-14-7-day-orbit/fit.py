"""Fit of two stars (A, B) in the third body, with and without the eclipsing pair (C, D)."""
from quad import *
from scipy.optimize import minimize
from multiprocessing import Pool
ph=phase(t)
SC=np.array([.003,.05,.2,.4,3,3,2,3.])
def V(p,pair=None,K3=12.2,Kp=-17.9):
    P,e,w,T,KA,KB,g,_=p[:8];e=min(abs(e),.9);I=inner(t,P,e,w,T);c=g+K3*wv;v=[c+KA*I,c-KB*I]
    if pair is not None:
        s=np.sin(2*np.pi*ph);d=g+Kp*wv;v+=[d-pair[0]*s,d+pair[1]*s]   # primary eclipse at phase 0: star C behind, then receding->negative for the star that was in front
    return v
def run(a):
    p0,T,pair,sel=a
    f=lambda x:solve(V(p0+x*SC,pair),T,sel=sel)[0]
    r=minimize(f,np.zeros(8),method='BFGS',options=dict(maxiter=60,gtol=.05));return r.fun,p0+r.x*SC
if __name__=='__main__':
    p=np.load('ecc.npy');J=[];L=[]
    for n in('F7','F9','G2'):
        for b in(8,):
            for KA,KB in((45,45),(60,60),(40,60),(60,40),(35,70),(70,35)):
                for e in(.05,.3):
                    for sg in(0,np.pi):
                        J.append((np.array([p[0],e,p[2]+sg,p[3],KA,KB,p[5],0]),[tpl(n,b)]*2,None,None));L.append((n,b))
    with Pool(9) as q:R=q.map(run,J,chunksize=1)
    for i in np.argsort([r[0] for r in R])[:14]:print(L[i],round(R[i][0],1),np.round(R[i][1],3),np.round(solve(V(R[i][1]),J[i][1])[1],3))
    b=min(R,key=lambda r:r[0]);np.save('ab.npy',b[1])
