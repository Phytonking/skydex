"""Three stars in the Gaia spectra: the two eclipsing stars (swings K1, K2, moving with the pair on the outer orbit as the eclipse delays say) and the third star (no inner swing; moves against the pair, w3 times the pair's speed). Real B-star templates, strengths free but not negative."""
from speed import *
from scipy.optimize import nnls
import itertools
def chn(Zs,vs,amp=False,wt=None):
    w=np.ones(len(q)) if wt is None else wt;A=[at(Z,v) for Z,v in zip(Zs,vs)];n=len(A);M=np.array([[(w*(a*b).sum(1)).sum() for b in A] for a in A]);r=np.array([(w*(a*q).sum(1)).sum() for a in A]);yy=(w*(q*q).sum(1)).sum();best=(yy,np.zeros(n))
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            S=list(S);z=np.linalg.solve(M[np.ix_(S,S)]+1e-9*np.eye(k),r[S])
            if z.min()>=0 and yy-z@r[S]<best[0]:u=np.zeros(n);u[S]=z;best=(yy-z@r[S],u)
    return best if amp else best[0]
def vel(x,V,S):K1,K2,g,g3,w3=x;return [g-K1*S+V,g+K2*S+V,g3-w3*V]
def tfit3(ZA,Z3,V=W,S=SI,x0=((220,220,-10,-10,1.),(300,300,-10,-10,1.),(150,280,-10,-10,1.),(280,150,-10,-10,1.)),wt=None,fixw=None):
    o=None
    for s in x0:
        s=list(s)
        def f(y):
            y=np.r_[y,fixw] if fixw is not None else y
            return 1e9 if not(60<y[0]<400 and 60<y[1]<400 and abs(y[4])<8) else chn([ZA,ZA,Z3],vel(y,V,S),wt=wt)+((y[2]-y[3])/25)**2
        z=np.array(s if fixw is None else s[:4],float);r=minimize(f,z,method='Nelder-Mead',options=dict(initial_simplex=np.array([z]+[z+np.eye(len(z))[i]*d for i,d in enumerate((30,30,20,20,.6)[:len(z)])]),xatol=1e-2,fatol=.02,maxiter=500))
        if o is None or r.fun<o.fun:o=r
    return (np.r_[o.x,fixw] if fixw is not None else o.x),o.fun
if __name__=='__main__':
    TT=(1,3,4,5);BB=(60,110,160,220,300);N=[(T,b) for T in TT for b in BB];Z={n:pack(D,grid(D,*n)).astype(np.float32) for n in N}
    J=[(a,b) for a in N for b in N if a[1]>=110 and (a[0]==b[0] or (a[0],b[0]) in((5,4),(5,1),(4,1),(1,4)))]
    def job(a):return a,*tfit3(Z[a[0]],Z[a[1]],x0=((220,220,-10,-10,1.),(300,300,-10,-10,1.)))
    with Pool(9) as P_:R=P_.map(job,J,2)
    R.sort(key=lambda r:r[2]);import pickle;pickle.dump(R,open('triple.pkl','wb'))
    for (a,b),x,c in R[:14]:
        _,z=chn([Z[a],Z[a],Z[b]],vel(x,W,SI),True);print('pair template %d width %d | third template %d width %d: K1 %.0f K2 %.0f means %.0f %.0f w3 %+.2f | strengths %.2f %.2f third %.2f (%.0f%% of the lines) misfit %.1f'%(*a,*b,*x,*z,100*z[2]/z.sum(),c),flush=True)
    (a,b),x,c=R[0];print('without third star: %.1f more'%(min(fit(Z[n],Z[n],W,False)[1] for n in N)-c),'| third star still (w3=0): +%.1f'%(tfit3(Z[a],Z[b],fixw=0.)[1]-c),'| pair gone: +%.1f'%(min(chn([Z[n]],[np.full(len(t),g)-w*W]) for n in N for g in range(-40,41,8) for w in(0,1,2))-c))
