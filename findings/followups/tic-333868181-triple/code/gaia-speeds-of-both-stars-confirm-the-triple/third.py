"""Mirror orbit test: does the third star give a quarter of the light? Its lines would move with the third star's own speed (same in both mirror orbits). Third spectrum = copy of the mean of A and B, strength s."""
import numpy as np
from scipy.optimize import minimize_scalar
from spec import *
Q=np.loadtxt('c_joint.csv',delimiter=',');o,_,_=nb.run(Q[:3],nb.start(Q[:3],*Q[3:14]),t-Q[15],np.array([0]));vC=o[:,17]*nb.AUD
B=np.array([49.75,49.02,.146,1.]);vA,vB=vel(B);w=W[:,None]
def s3(F,vC,s):  # F = x(A + s/2 C) + y(B + s/2 C): each star's spectrum also appears, weakened, at the third star's speed
    a=ph(vA)+s/2*ph(vC);b=ph(vB)+s/2*ph(vC);R=.005*w.sum();aa=(w*abs(a)**2).sum(0)+R;bb=(w*abs(b)**2).sum(0)+R;ab=(w*np.conj(a)*b).sum(0);p=(w*np.conj(a)*F).sum(0);z=(w*np.conj(b)*F).sum(0);D=aa*bb-abs(ab)**2;x=(bb*p-ab*z)/D;y=(aa*z-np.conj(ab)*p)/D;return (w*abs(F-x*a-y*b)**2).sum(),x,y,a,b
def best(F,vC):r=minimize_scalar(lambda s:s3(F,vC,s)[0]/SC,bounds=(-.6,1.2),method='bounded');return r.x,s3(F,vC,0)[0]/SC-r.fun
SC=s3(F,vC,0)[0]/F.size
print('third star speed in the visits: %.1f to %.1f km/s'%(vC.min(),vC.max()));s,g=best(F,vC);print('strength of a third set of lines, 1 = as strong as A or B: %.3f, misfit gain %.1f'%(s,g))
R=np.random.default_rng(5);x=[best(F[i],vC)[0] if 0 else None for i in[]]
def boot(i):
    k=np.random.default_rng(i).integers(0,len(t),len(t));global w,vA,vB;a0=(w,vA,vB);w,vA,vB=W[k][:,None],a0[1][k],a0[2][k];r=best(F[k],vC[k])[0];w,vA,vB=a0;return r
x=np.array([boot(i) for i in range(60)]);print('visits drawn again: %.3f +- %.3f'%(x.mean(),x.std()))
x=np.array([best(F,R.permutation(vC))[0] for _ in range(60)]);print('speeds of the third star shuffled: %.3f +- %.3f'%(x.mean(),x.std()))
for s0,n in((0.,'nothing planted'),(2*.255/.745,'planted: third star with 25.5% of the light')):
    _,x,y,_,_=s3(F,vC,s if 0 else 0.);z=[]
    for i in range(30):
        a=ph(vA)+s0/2*ph(vC);b=ph(vB)+s0/2*ph(vC);G_=x*a+y*b+np.sqrt(SC/2/W)[:,None]*(R.normal(size=F.shape)+1j*R.normal(size=F.shape));z.append(best(G_,vC)[0])
    print(n,'strength put in %.3f, found %.3f +- %.3f'%(s0,np.mean(z),np.std(z)))
