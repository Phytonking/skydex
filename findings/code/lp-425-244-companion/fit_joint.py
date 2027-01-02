# LP 425-244: joint fit of Gaia visits and the UCAC5 mean motion 2001-2015 (emcee); variants as stress tests
import sys,json,math,numpy as np,emcee; sys.path[:0]=['lib','wob','hvy']; import orbit as O,f as F; from b import rows,rob,cost; from multiprocessing import Pool
I='658854172256346752'; Z=next(z for z in json.load(open('orp/b.json')) if z['id']==I); D0=O.reduce_epochs(rows(I)); MS=Z['m']
OBS=np.array([61.88,-304.53]); ERR=np.array([1.9,1.7]); TA,TB=2015.-2017.5,2000.995-2017.5
H={k:np.array(v) for k,v in dict(t=[TA,TB,TA,TB],psi=[math.pi/2,math.pi/2,0,0],f=[0.]*4,y=[0.]*4).items()}
def lp(th,d,s,use,full=False):
    if not(math.log(2)<th[0]<math.log(300) and 0<=th[1]<.95 and abs(th[2])<=math.exp(th[0])*.5+.01): return -np.inf
    P,e,T=math.exp(th[0]),th[1],th[2]; M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); B=np.hstack([O.base(H,1),O.orbit_cols(H,P,e,T)]); B=np.array([B[0]-B[1],B[2]-B[3]])/(TA-TB)
    w=1/s; y=d['y']
    for _ in range(4):
        MM,yy,ww=(np.vstack([M,B]),np.r_[y,OBS],np.r_[w,1/ERR]) if use else (M,y,w)
        c=O.lsq(MM,yy,ww)[0]; r=y-M@c; w=1/s/np.sqrt(1+(r/s/3)**2)
    l=-.5*np.sum(9*np.log1p((r/s)**2/9))-th[0]*0; q=(B@c-OBS)/ERR
    if use: l-=.5*np.sum(q**2)
    a,inc=O.campbell(*c[-4:]); l-=2*math.log(max(a,1e-3))
    return (l,P,e,T,a,inc,c[2],float(np.sqrt(np.mean(r**2))),float(np.sum(np.minimum((r/s)**2,16))),float(q@q)) if full else (l if np.isfinite(l) else -np.inf)
def run(n,d,fl,use,ms,N=5000):
    s=np.hypot(d['s'],fl); rng=np.random.default_rng(2); p=[]
    while len(p)<60:
        P=math.exp(rng.uniform(math.log(6),math.log(60))); v=[math.log(P),rng.uniform(.02,.7),rng.uniform(-min(P/2,6),min(P/2,6))]; l=lp(v,d,s,use); 
        if np.isfinite(l): p.append((l,v))
        if len(p)==60 and not hasattr(run,'x'): pass
    # keep the best of a wide random start
    for _ in range(3000):
        P=math.exp(rng.uniform(math.log(6),math.log(60))); v=[math.log(P),rng.uniform(.02,.7),rng.uniform(-min(P/2,6),min(P/2,6))]; p.append((lp(v,d,s,use),v))
    p.sort(key=lambda z:-z[0]); p=np.array([v for _,v in p[:60]])
    with Pool(12) as pool:
        sm=emcee.EnsembleSampler(60,3,lp,args=(d,s,use),pool=pool,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); sm.run_mcmc(p,N)
    A=np.array([lp(x,d,s,use,True) for x in sm.get_chain(discard=N//3,thin=20,flat=True)]); m=np.array([F.mass(q[4],q[1],q[6],ms) for q in A]); pc=lambda x:np.round(np.percentile(x,[2.5,16,50,84,97.5]),3)
    b=A[A[:,0].argmax()]; print('##',n,'visits',len(d['t']),'tau',np.round(sm.get_autocorr_time(tol=0)),'best chi2 visits %.1f, motion %.2f, rms %.3f'%(b[8],b[9],b[7]))
    for k,v in(('P',A[:,1]),('e',A[:,2]),('Tp',A[:,3]+2017.5),('a',A[:,4]),('i',A[:,5]),('plx',A[:,6]),('m2',m)): print('  ',k,pc(v))
    print('   above 0.075:',(m>.075).mean().round(3),'sep now arcsec',pc(np.cbrt(ms+m)*A[:,1]**(2/3)*A[:,6]/1000)); sys.stdout.flush(); return A,m
if __name__=='__main__':
    s=np.hypot(D0['s'],Z['fl']); print('mass of star',MS,'floor',Z['fl'],'G',Z['G'],'span',np.ptp(D0['t']))
    for q in(1,2,3): c,r=rob(O.base(D0,q),D0['y'],s); print('order',q,'rms %.3f'%np.sqrt(np.mean(r**2)),'chi2 %.0f'%cost(r,s))
    A,m=run('joint',D0,Z['fl'],True,MS); np.save('orp/lp425_joint.npy',np.column_stack([A,m]))
    run('Gaia only',D0,Z['fl'],False,MS,3000)
    sub=lambda k:{a:b[k] for a,b in D0.items()}; n=len(D0['t'])
    for j in range(3): run(f'joint, a third left out {j}',sub(np.arange(n)%3!=j),Z['fl'],True,MS,3000)
    run('joint, star 0.20',D0,Z['fl'],True,.20,2500); run('joint, star 0.33',D0,Z['fl'],True,.33,2500)
