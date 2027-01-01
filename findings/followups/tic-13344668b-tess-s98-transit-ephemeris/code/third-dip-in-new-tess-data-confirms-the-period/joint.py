"""Speeds + Gaia orbit + length of the dips + density of the star: what stretch and mass agree with everything?"""
import numpy as np, orb as O, fit3 as F
from scipy.stats import gaussian_kde
Z=np.load('d/post.npy')[::7]; k,b,L=Z[:,3],Z[:,4],Z[:,5]; v=np.sqrt((1+k)**2-b*b)/(L/48); lr=np.log((v*F.P/2/np.pi)**3*4*np.pi**2/(F.G*(F.P*86400)**2)/(4/3*np.pi*F.SUN)); r=np.random.default_rng(4)
# the density the chains would give with no data (flat track and length): divided out
K0,B0,L0=r.uniform(.12,.17,60000),r.uniform(0,1.15,60000),r.uniform(2.9,4,60000); g=B0<1+K0; v0=np.sqrt((1+K0[g])**2-B0[g]**2)/(L0[g]/48); l0=np.log((v0*F.P/2/np.pi)**3*4*np.pi**2/(F.G*(F.P*86400)**2)/(4/3*np.pi*F.SUN))
kd,k0=gaussian_kde(lr),gaussian_kde(l0); gr=np.linspace(0,5,500); like=kd(gr)/np.maximum(k0(gr),1e-3); like/=like.max(); pd=lambda x:np.interp(x,gr,like,0,0)
J={'speeds, Gaia orbit':([O.RAW,O.G],O.gaia),'same with air zero':([O.S,O.G],O.gaia),'speeds only':([O.RAW,O.G],0),'speeds only, air zero':([O.S,O.G],0),'Gaia orbit only':(None,0)}
def po(n): return O.post((*J[n],5),200000) if J[n][0] else None
from multiprocessing import Pool
with Pool(4) as p: PO=dict(zip(J,p.map(po,J,chunksize=1)))
for n,(sets,pr) in J.items():
    N=200000
    if sets: K,e,w,j,_=PO[n]
    else: e,w=r.normal(.6057,.0868,N),r.normal(149.3,7.38,N); g=(e>0)&(e<.95); e,w=e[g],w[g]; K=r.normal(3.37,.19,len(e))/np.sqrt(1-e*e)
    m=np.random.default_rng(3).normal(.70,.03,len(K)); R=r.normal(.70,.03,len(K)); ds=(1+e*np.sin(np.radians(w)))**3/np.maximum(1-e*e,1e-3)**1.5; x=np.log(ds*m/R**3); W=pd(x); i=r.choice(len(K),20000,p=W/W.sum()); print('%-20s before: star looks denser by %s | with the dips: stretch %s angle %s K %s mass %s (%d effective)'%(n,O.q(ds,'%.1f'),O.q(e[i]),O.q(w[i],'%.0f'),O.q(K[i],'%.2f'),O.q(O.mass(K[i],e[i],.70),'%.1f'),W.sum()**2/(W**2).sum()),'| share of the orbit samples the dips accept at all %.3f'%W.mean(),'K x sqrt(1-e2)',O.q(K[i]*np.sqrt(1-e[i]**2),'%.2f'))
print('dips ask for a star denser by',O.q(np.exp(lr)/(.70/.70**3),'%.1f'))
