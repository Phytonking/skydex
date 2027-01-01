"""Orbit of TOI-6618 from our FEROS speeds, the entry's and Gaia's; period and dip time fixed by TESS; colours; line shape; second light; mass"""
import csv,sys,numpy as np
from multiprocessing import Pool
P,T0=35.78910,2997.4604
def col(f,k): return np.array([float(r[k]) if r[k] not in('','null') else np.nan for r in csv.DictReader(open(f))])
g=dict(t=col('gaia_rv.csv','t'),v=col('gaia_rv.csv','v'),e=col('gaia_rv.csv','e')); F=lambda a,b:dict(t=col('fer.csv','t'),v=col('fer.csv',a),e=col('fer.csv',b))
E=dict(t=col('fer.csv','t'),v=col('entry/eso_velocities.csv','velocity_km_s'),e=np.full(12,.05))
EC=np.arange(0,.6,.02); WW=np.arange(0,360,6)
def base(t,ec,w):
    w=np.radians(w); nu=np.pi/2-w; Ea=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2)); M=2*np.pi*(t-T0)/P+Ea-ec*np.sin(Ea); A=M.copy()
    for _ in range(40): A=A-(A-ec*np.sin(A)-M)/(1-ec*np.cos(A))
    return np.cos(2*np.arctan2(np.sqrt(1+ec)*np.sin(A/2),np.sqrt(1-ec)*np.cos(A/2))+w)+ec*np.cos(w)
JT=np.r_[0,np.geomspace(.01,.6,14)]
def post(sets,N=20000,seed=1):
    """all orbits on a grid of e and angle; K and levels solved; extra noise free for the spectra; returns samples of K,e,w"""
    L=[];K=[];S=[]
    ew=[(e,w) for e in EC for w in WW]
    for e,w in ew:
        best=[]
        for j in JT:
            A=np.zeros((1+len(sets),1+len(sets))); b=np.zeros(1+len(sets)); yy=0; ll=0
            for i,s in enumerate(sets):
                q=base(s['t'],e,w); W=1/(s['e']**2+(j*j if len(s['t'])==12 else 0)); X=np.zeros((len(q),len(b))); X[:,0]=q; X[:,i+1]=1; A+=(X*W[:,None]).T@X; b+=(X*W[:,None]).T@s['v']; yy+=(s['v']**2*W).sum(); ll+=.5*np.log(W).sum()
            z=np.linalg.solve(A,b); C=np.linalg.inv(A); best.append((ll-.5*(yy-b@z)+.5*np.log(np.linalg.det(C)),z[0],np.sqrt(C[0,0]),j))
        for l,k,s,j in best: L.append(l); K.append(k); S.append((e,w,s,j))
    L=np.array(L); K=np.array(K); S=np.array(S); w=np.exp(L-L.max())*(K>0); r=np.random.default_rng(seed); i=r.choice(len(L),N,p=w/w.sum()); return r.normal(K[i],S[i,2]),S[i,0]+r.uniform(-.01,.01,N),S[i,1]+r.uniform(-3,3,N),S[i,3],L.max()
def q(x,f='%.3f'): return (f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
def mass(K,e,M=1.2,eM=.14,inc=89.,seed=3):
    M=np.random.default_rng(seed).normal(M,eM,len(K)); f=1.036149e-7*K**3*P*np.maximum(1-e*e,.01)**1.5; m=np.full(len(K),.03)
    for _ in range(60): m=(f*(M+m)**2)**(1/3)/np.sin(np.radians(inc))
    return m*1047.57
SETS={'our speeds':[F('v','e')],'entry speeds':[E],'our speeds and Gaia':[F('v','e'),g],'Gaia alone':[g],'our blue':[F('blue','eb')],'our middle':[F('mid','em')],'our red':[F('red','er')]}
def run(n): return n,post(SETS[n])
if __name__=='__main__':
    with Pool(7) as p: O=dict(p.map(run,SETS,chunksize=1))
    for n,(K,e,w,j,L) in O.items(): print('%-20s K %s km/s, stretch %s, angle %s, extra noise %.3f, mass %s Jupiters (star 1.20 +- .14)'%(n,q(K),q(np.abs(e)),q(w,'%.0f'),np.median(j),q(mass(K,e),'%.1f')))
    K,e,w,j,L=O['our speeds and Gaia']; print('   with a star of 1.36 +- .06: mass',q(mass(K,e,1.36,.06),'%.1f'),'; e sin w',q(e*np.sin(np.radians(w)))); ds=(1+e*np.sin(np.radians(w)))**3/(1-e*e)**1.5; print('   the dips should then show the star denser by a factor',q(ds)); np.save('d/orb.npy',np.array([K,e,w]))
    a,b=O['our blue'],O['our red']; print('swing blue minus red: %.3f +- %.3f km/s'%(np.median(a[0])-np.median(b[0]),np.hypot(a[0].std(),b[0].std())))
