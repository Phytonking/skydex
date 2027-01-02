# control: the same code on eps Indi Ba,Bb, masses known from Chen et al. 2022 (66.9 and 53.3 MJ, P 11.0 yr, e 0.54)
import sys,csv,math,json,os,numpy as np; sys.path.insert(0,'lib'); csv.field_size_limit(10**9); import orbit as O, aip
os.environ['OMP_NUM_THREADS']='1'
I=('6412596012147286784','6412596012148550528'); aip.fetch([i for i in I if not os.path.exists(f'img/ep/{i}_EPOCH_ASTROMETRY.csv')],'EPOCH_ASTROMETRY','img/ep') if not all(os.path.exists(f'img/ep/{i}_EPOCH_ASTROMETRY.csv') for i in I) else 0
def load(i,bl):
    R=list(csv.DictReader(open(f'img/ep/{i}_EPOCH_ASTROMETRY.csv')))
    for r in R:
        if bl: r['blended']='false'
    return O.reduce_epochs(R),(float(R[0]['ra0']),float(R[0]['dec0']))
A,ra=load(I[0],False); B,rb=load(I[1],False); off=np.array([(rb[0]-ra[0])*math.cos(math.radians(ra[1]))*3.6e6,(rb[1]-ra[1])*3.6e6])
# no perspective terms for the other pair; eps Indi needs them: parallax 270 mas, rv -40 km/s
def persp(d,pl,pa,pd,rv=-40.5): k=-2.046e-9*pl*rv; return .5*2*k*.5*d['t']**2*(np.sin(d['psi'])*pa+np.cos(d['psi'])*pd)
if __name__=='__main__': print('A',None if A is None else len(A['t']),'B',None if B is None else len(B['t']),'off',off)
SA,SB=.6,2.
yA=A['y']-persp(A,270.7,3987,-2505); yB=B['y']-persp(B,270.7,3987,-2505)+np.sin(B['psi'])*off[0]+np.cos(B['psi'])*off[1]
bA,bB=O.base(A,1),O.base(B,1)
if __name__=='__main__':
    for n,y,d in(('A',yA,A),('B',yB,B)):
        for o in(1,2,3): W=1/np.hypot(d['s'],.6); c,chi=O.lsq(O.base(d,o),y,W); print(n,o,c.round(2),'chi2/n',round(chi/len(y),1))
P0=np.diag([1e-10]*5+[1/3e3**2]*4); Y=np.r_[yA,yB]; W=np.r_[1/np.hypot(A['s'],SA),1/np.hypot(B['s'],SB)]
def lp(q,full=False):
    lP,e,tau,f=q; P=math.exp(lP)
    if not(5<P<300 and 0<=e<.95 and 0<=tau<1 and .02<f<.6): return -np.inf
    Tp=tau*P; X=np.vstack([np.hstack([bA,-f*O.orbit_cols(A,P,e,Tp)]),np.hstack([bB,(1-f)*O.orbit_cols(B,P,e,Tp)])])*W[:,None]; N=X.T@X+P0; b=X.T@(Y*W); c=np.linalg.solve(N,b); chi=float(((Y*W)**2).sum()-b@c); a,i=O.campbell(*c[5:])
    if full: M=(a/c[2])**3/P**2; return [P,e,f,a/c[2],i,M*1047.6,M*f*1047.6,M*(1-f)*1047.6,c[2],chi]
    return -.5*chi-.5*np.linalg.slogdet(N)[1]-3*math.log(max(a,1))
if __name__=='__main__':
    import emcee; from concurrent.futures import ProcessPoolExecutor; rng=np.random.default_rng(0); c=np.array([(rng.uniform(math.log(6),math.log(60)),rng.uniform(0,.9),rng.uniform(),rng.uniform(.2,.58)) for _ in range(8000)])
    with ProcessPoolExecutor() as x:
        v=np.array(list(x.map(lp,c,chunksize=100))); s=emcee.EnsembleSampler(64,4,lp,pool=x,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); s.run_mcmc(c[np.argsort(-v)[:64]],9000)
    R=np.array([lp(q,True) for q in s.get_chain(discard=4000,thin=50,flat=True)]); print('N',len(Y))
    for n,k in zip(('P','e','f','a au','incl','Mtot','M_Bb','M_Ba','plx','chi2'),range(10)): print(n,np.round(np.percentile(R[:,k],[2.5,16,50,84,97.5]),2))
