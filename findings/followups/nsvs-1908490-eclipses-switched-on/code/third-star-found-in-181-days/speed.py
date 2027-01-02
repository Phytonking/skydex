"""Speed of the whole pair in 45 Gaia spectra: both stars from real B-star templates, round inner orbit on the clock of the eclipses, and the outer swing foretold by the eclipse delays times a factor w (1 = as foretold). Control: outer dates shuffled, other outer phases."""
from temp import *
from joint import ofit,kep
import sys
t,D=load('d/nsvs');q=qpack(D);o=ofit((181.,1e-4,0.),full=True);p=o[1];Pn=1.193639;T0n=-352.6105
def delay(x):return p[0]+p[1]*(x-1500)/1000+np.array(kep(x,181.,1e-4,o[5])).T@p[2:]
W=(delay(t+.5)-delay(t-.5)-p[1]/1000)/1440*C          # km/s, + = moving away
SI=np.sin(2*np.pi*(t-delay(t)/1440-T0n)/Pn)            # star 1 hidden at phase 0: moves towards us after it
print('spectra',len(t),'foretold swing +-%.1f km/s'%abs(W).max())
def fit(ZA,ZB,V,free=True,x0=(250,250,0,0),w0=None):
    f=lambda x:ch(ZA,ZB,q,x[2]-x[0]*SI+(x[3] if free else 0)*V,x[2]+x[1]*SI+(x[3] if free else 0)*V) if 0<x[0]<420 and 0<x[1]<420 else 1e9
    n=4 if free else 3;x0=np.array(x0[:n],float);r=min((minimize(f,np.r_[a,b,x0[2:]],method='Nelder-Mead',options=dict(initial_simplex=np.array([np.r_[a,b,x0[2:]]]+[np.r_[a,b,x0[2:]]+np.eye(n)[i]*s for i,s in enumerate((30,30,20,.8)[:n])]),xatol=1e-2,fatol=.02,maxiter=500)) for a,b in((250,250),(180,300),(300,180))),key=lambda r:r.fun);return r.x,r.fun
if __name__=='__main__':
    N=[(T,b) for T in(1,3,4,5) for b in(110,160,220,300)]
    with Pool(8) as P_:Z=P_.starmap(lambda *a:0,[]) if 0 else [pack(D,grid(D,*a)).astype(np.float32) for a in N]
    def job(i):return N[i],*fit(Z[i],Z[i],W),fit(Z[i],Z[i],W,False)[1]
    with Pool(8) as P_:R=P_.map(job,range(len(N)),1)
    R.sort(key=lambda r:r[2])
    for n,x,c,c0 in R[:8]:_,z=ch(Z[N.index(n)],Z[N.index(n)],q,x[2]-x[0]*SI+x[3]*W,x[2]+x[1]*SI+x[3]*W,None,True);print('template %d width %d: K1 %.0f K2 %.0f mean %.0f w %+.2f strengths %.2f %.2f misfit %.1f, without outer swing +%.1f'%(*n,*x,*z,c,c0-c))
    i=N.index(R[0][0]);R0=np.random.default_rng(2);g=np.cumsum(np.r_[0,np.diff(t)>1]);U=np.unique(g);VU=np.array([W[g==u].mean() for u in U]);c0=R[0][3]
    def sh(s):V=VU[np.random.default_rng(s).permutation(len(U))][g];x,c=fit(Z[i],Z[i],V);return c0-c,x[3]
    with Pool(9) as P_:S=np.array(P_.map(sh,range(200),2))
    print('shuffled dates: gain median %.1f, 95%% %.1f, highest %.1f; as good as real (%.1f): %d of 200; spread of w %.2f'%(np.median(S[:,0]),np.percentile(S[:,0],95),S[:,0].max(),c0-R[0][2],(S[:,0]>=c0-R[0][2]).sum(),S[:,1].std()))
