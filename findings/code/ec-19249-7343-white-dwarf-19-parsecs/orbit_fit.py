# EC 19249-7343: orbit of both stars from Gaia visits and speckle positions. argument: nospeckle to leave those out
import sys,csv,math,json,os,numpy as np; os.environ['OMP_NUM_THREADS']='1'; sys.path.insert(0,'lib'); csv.field_size_limit(10**9); import orbit as O
NS='nospeckle' in sys.argv; I=('6415630939116638464','6415630939119055872')
def load(i,bl):
    R=list(csv.DictReader(open(f'wgh/ep/{i}_EPOCH_ASTROMETRY.csv')))
    for r in R:
        if bl: r['blended']='false'
    return O.reduce_epochs(R),(float(R[0]['ra0']),float(R[0]['dec0']))
A,ra=load(I[0],False); B,rb=load(I[1],True); off=np.array([(rb[0]-ra[0])*math.cos(math.radians(ra[1]))*3.6e6,(rb[1]-ra[1])*3.6e6])
cA,_=O.lsq(O.base(A,3),A['y'],1/np.hypot(A['s'],.3)); S,C,t=np.sin(B['psi']),np.cos(B['psi']),B['t']; g=B['y']-O.base(B,3)@cA+S*off[0]+C*off[1]
xy=lambda r,p:(1e3*r*math.sin(math.radians(p)),1e3*r*math.cos(math.radians(p)))
SP=[(2019.5366,*xy(.6704,175.4),8.),(2020.7693,*xy(.6299,169.1),8.)]
# smooth relative path, robust, to tell visits of the faint star from visits of the bright one
from scipy.optimize import least_squares
X=np.array([S,C,S*t,C*t,S*t*t,C*t*t]).T; XX=np.vstack([X]+[[[1,0,d,0,d*d,0],[0,1,0,d,0,d*d]] for d in(0.,*(s[0]-2017.5 for s in SP))]); YY=np.r_[g,-71.3,-722.9,[v for s in SP for v in s[1:3]]]; nS=2+2*len(SP); big=np.r_[abs(g)>100,np.ones(nS,bool)]
r=least_squares(lambda q:((YY-XX@q)/np.r_[np.full(len(g),6.),20.,20.,np.full(2*len(SP),8.)])[big],np.r_[-71,-723,50,15,0,0],loss='cauchy',x_scale=[10,10,5,5,2,2]); pr=XX[:len(g)]@r.x; m=abs(g-pr)<4
if __name__=='__main__': print('A',len(A['t']),'B all',len(t),'used',m.sum(),'path',r.x.round(1)); print([(round(a,2),round(b),round(c,1)) for a,b,c in zip(t,g,g-pr)])
B={k:B[k][m] for k in B}; fb=max(.6,float(np.sqrt(np.mean((g-pr)[m]**2)))*1.2); SA=.35
yA=A['y']; yB=B['y']+np.sin(B['psi'])*off[0]+np.cos(B['psi'])*off[1]; PT=[] if NS else SP; hd=dict(t=np.array([s[0]-2017.5 for s in PT for _ in(0,1)]),psi=np.array([x for s in PT for x in(math.pi/2,0.)]))
Y=np.r_[yA,yB,[v for s in PT for v in s[1:3]]]; W=np.r_[1/np.hypot(A['s'],SA),1/np.hypot(B['s'],fb),[1/s[3] for s in PT for _ in(0,1)]]; bA,bB=O.base(A,1),O.base(B,1); Z=np.zeros((len(hd['t']),5)); P0=np.diag([1e-8]*5+[1/3e3**2]*4)
def lp(q,full=False):
    lP,e,tau,f=q; P=math.exp(lP)
    if not(5<P<500 and 0<=e<.95 and 0<=tau<1 and .02<f<.9): return -np.inf
    Tp=tau*P; M_=[np.hstack([bA,-f*O.orbit_cols(A,P,e,Tp)]),np.hstack([bB,(1-f)*O.orbit_cols(B,P,e,Tp)])]+([np.hstack([Z,O.orbit_cols(hd,P,e,Tp)])] if PT else []); X=np.vstack(M_)*W[:,None]
    N=X.T@X+P0; b=X.T@(Y*W); c=np.linalg.solve(N,b); chi=float(((Y*W)**2).sum()-b@c); a,i=O.campbell(*c[5:])
    if full:
        c=np.random.default_rng(int(abs(lP*1e7))%2**31).multivariate_normal(c,np.linalg.inv(N)); a,i=O.campbell(*c[5:]); M=(a/c[2])**3/P**2
        pos=[(float((O.orbit_cols(dict(t=np.array([y-2017.5]),psi=np.array([p])),P,e,Tp)@c[5:])[0])) for y in(2019.5366,2020.7693,2025.5,2027.) for p in(math.pi/2,0.)]; return [P,e,Tp,f,a/c[2],i,M,M*f,M*(1-f),c[2],chi,*pos]
    return -.5*chi-.5*np.linalg.slogdet(N)[1]-3*math.log(max(a,1))
if __name__=='__main__':
    import emcee; from concurrent.futures import ProcessPoolExecutor; rng=np.random.default_rng(0); c=np.array([(rng.uniform(math.log(8),math.log(150)),rng.uniform(0,.9),rng.uniform(),rng.uniform(.3,.8)) for _ in range(6000)])
    with ProcessPoolExecutor() as x:
        v=np.array(list(x.map(lp,c,chunksize=100))); s=emcee.EnsembleSampler(64,4,lp,pool=x,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); s.run_mcmc(c[np.argsort(-v)[:64]],8000)
    R=np.array([lp(q,True) for q in s.get_chain(discard=4000,thin=50,flat=True)]); np.save('wgh/post_'+('ns' if NS else 'sp')+'.npy',R); print('N',len(Y),'floor B',round(fb,1))
    for n,k in zip(('P','e','Tp','f','a au','incl','Mtot','M_B','M_A','plx','chi2'),range(11)): print(n,np.round(np.percentile(R[:,k],[2.5,16,50,84,97.5]),3))
    for k,y in enumerate((2019.54,2020.77,2025.5,2027.)): E,N_=R[:,11+2*k],R[:,12+2*k]; print(y,'sep',np.percentile(np.hypot(E,N_),[2.5,16,50,84,97.5]).round(),'PA',np.percentile(np.degrees(np.arctan2(E,N_))%360,[2.5,16,50,84,97.5]).round(1))
