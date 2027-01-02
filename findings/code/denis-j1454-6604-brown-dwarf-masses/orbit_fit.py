# orbit from both stars and Hubble: linear parameters solved for, (P,e,Tp,f) sampled
import sys,json,math,numpy as np; sys.argv=['x']; exec(open('img/f.py').read().split("print('B epochs")[0])
from concurrent.futures import ProcessPoolExecutor
import os; os.environ['OMP_NUM_THREADS']='1'
w=1/np.hypot(A['s'],.3); cA,_=O.lsq(O.base(A,3),A['y'],w)
g=Bx['y']-O.base(Bx,3)@cA+np.sin(Bx['psi'])*off[0]+np.cos(Bx['psi'])*off[1]; x,y=360.9+16.3*Bx['t']-8.4*Bx['t']**2,-223.2+29.3*Bx['t']+4.7*Bx['t']**2; m=(abs(g)>100)&(abs(g-(x*np.sin(Bx['psi'])+y*np.cos(Bx['psi'])))<20)
B={k:Bx[k][m] for k in Bx}; SA,SB,SH=.45,3.5,4.
yA=A['y']; yB=B['y']+np.sin(B['psi'])*off[0]+np.cos(B['psi'])*off[1]   # both measured from the reference point of the bright star
Y=np.r_[yA,yB,hst]; W=np.r_[1/np.hypot(A['s'],SA),1/np.hypot(B['s'],SB),1/SH,1/SH]; hd=dict(t=np.array([th,th]),psi=np.array([math.pi/2,0.]))
bA,bB=O.base(A,1),O.base(B,1); Z=np.zeros((2,5)); P0=np.diag([1e-8]*5+[1/3e3**2]*4)
def lp(q,full=False):
    lP,e,tau,f=q; P=math.exp(lP)
    if not(5<P<300 and 0<=e<.95 and 0<=tau<1 and .02<f<.6): return -np.inf
    Tp=tau*P; X=np.vstack([np.hstack([bA,-f*O.orbit_cols(A,P,e,Tp)]),np.hstack([bB,(1-f)*O.orbit_cols(B,P,e,Tp)]),np.hstack([Z,O.orbit_cols(hd,P,e,Tp)])])*W[:,None]
    N=X.T@X+P0; b=X.T@(Y*W); c=np.linalg.solve(N,b); chi=float(((Y*W)**2).sum()-b@c); a,i=O.campbell(*c[5:]); 
    L=-.5*chi-.5*np.linalg.slogdet(N)[1]-3*math.log(max(a,1))   # flat in log a and orientation
    if full:
        c=np.random.default_rng(int(abs(lP*1e7))%2**31).multivariate_normal(c,np.linalg.inv(N)); a,i=O.campbell(*c[5:]); M=(a/c[2])**3/P**2; r=Y*W-X@c; return [P,e,Tp,f,a/c[2],i,M,M*f,M*(1-f),c[2],c[3],c[4],chi,*c[5:]]
    return L
if __name__=='__main__':
    import emcee; rng=np.random.default_rng(0); c=np.array([(rng.uniform(math.log(8),math.log(80)),rng.uniform(0,.8),rng.uniform(),rng.uniform(.2,.55)) for _ in range(6000)])
    with ProcessPoolExecutor() as x:
        v=np.array(list(x.map(lp,c,chunksize=100))); p0=c[np.argsort(-v)[:64]]; print('best start',np.sort(v)[-3:])
        s=emcee.EnsembleSampler(64,4,lp,pool=x,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); s.run_mcmc(p0,30000); print('acc',s.acceptance_fraction.mean(),'tau',s.get_autocorr_time(quiet=True).round(0))
    F=s.get_chain(discard=8000,thin=60,flat=True); R=np.array([lp(q,True) for q in F]); np.save('img/post.npy',R)
    print('N',len(Y),'transits A',len(yA),'B',len(yB))
    for n,k,u in(('P',0,1),('e',1,1),('Tp',2,1),('mass fraction B',3,1),('a au',4,1),('incl',5,1),('Mtot MJ',6,1047.6),('M_B MJ',7,1047.6),('M_A MJ',8,1047.6),('plx',9,1),('pmra',10,1),('pmdec',11,1),('chi2',12,1)): print(n,np.round(np.percentile(R[:,k]*u,[2.5,16,50,84,97.5]),3))
