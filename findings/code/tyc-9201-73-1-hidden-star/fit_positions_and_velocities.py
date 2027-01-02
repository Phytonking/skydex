# TYC 9201-73-1: compare a dark companion with a normal star (its light shrinks the wobble Gaia sees by the amount its mass demands)
import sys,json,math,numpy as np,emcee; sys.path[:0]=['lib','wob','hvy']; import n as N; O=N.O; from multiprocessing import Pool
TT=np.array([(3.0,1.3),(4.0,1.10),(4.6,1.0),(5.5,.88),(6.3,.78),(7.0,.70),(7.6,.64),(8.2,.58),(8.9,.50),(9.5,.43),(10.1,.36),(10.8,.28),(11.6,.20),(12.3,.16),(13.3,.12),(14.5,.10),(16,.08)])
MG=lambda m:float(np.interp(-m,-TT[:,1],TT[:,0]))
I=sys.argv[1]; KIND=sys.argv[2]; STEPS=int(sys.argv[3]); Z={z['id']:z for z in json.load(open('wob/b.json'))}[I]
d=O.reduce_epochs(N.rows(I)); s=np.hypot(d['s'],Z['fl']); rv=N.load(I,[(2018.972-2017.5,7.878,.5)] if I.startswith('5221') else []); MTOT=Z['M']
# parameters: lnP, e cos w', e sin w' style replaced by sqrt(e)cos/sin of phase angle at 2017.5; lnm2, cos i, Omega, omega, gamma, m1
def lp(x,full=False):
    lnP,h,k,lam,lm,ci,Om,g,m1=x; e=h*h+k*k
    if not(math.log(2)<lnP<math.log(200) and e<.95 and abs(ci)<1 and -4<lm<2 and .5<m1<1.5 and abs(lam)<7 and abs(Om)<7): return -np.inf
    P=math.exp(lnP); w=math.atan2(k,h); M0=lam-w; T=-M0/(2*math.pi)*P; m2=math.exp(lm); B=m2/(m1+m2)
    a1=(P*P*(m1+m2))**(1/3)*B; q=1.
    if KIND=='star': f=10**(-.4*(MG(m2)-MG(m1))) if m2<m1 else 1.; q=1-(f/(1+f))/B
    if q<=0: return -np.inf
    plx=7.56 if I.startswith('5221') else 7.71
    a=a1*q*plx; cw,sw,cO,sO=math.cos(w),math.sin(w),math.cos(Om),math.sin(Om); TI=a*np.array([cw*sO+sw*cO*ci,-sw*sO+cw*cO*ci,cw*cO-sw*sO*ci,-sw*cO-cw*sO*ci])
    oc=O.orbit_cols(d,P,e,T)@TI; Bm=O.base(d,1); y=d['y']-oc; W=1/s
    for _ in range(3): r=y-Bm@O.lsq(Bm,y,W)[0]; W=1/s/np.sqrt(1+(r/s/3)**2)
    r=y-Bm@O.lsq(Bm,y,W)[0]; K=2*math.pi*a1*math.sqrt(1-ci*ci)/P/math.sqrt(1-e*e)*4.740470
    E=O.kepler(2*np.pi*(((rv[:,0]-T)/P)%1),e); nu=2*np.arctan2(math.sqrt(1+e)*np.sin(E/2),math.sqrt(1-e)*np.cos(E/2)); z=(rv[:,1]-g-K*(np.cos(nu+w)+e*math.cos(w)))/rv[:,2]
    l=-.5*np.sum(9*np.log1p((r/s)**2/9))-.5*np.sum(5*np.log1p(z**2/5))-.5*((m1-Z['m'])/.07)**2
    return (l,P,e,T+2017.5,m2,math.degrees(math.acos(ci)),q,K,g,m1,a,float(np.sum(z*z)),float(np.sqrt(np.mean(r*r)))) if full else (l if np.isfinite(l) else -np.inf)
from scipy.optimize import minimize
def _f(x):
    g=lambda v:-lp(v) if np.isfinite(lp(v)) else 1e9
    for _ in range(3): x=minimize(g,x,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,adaptive=True)).x
    return (-g(x),list(x))
if __name__=='__main__':
    from scipy.optimize import minimize
    p=np.load(f'wob/post_{I}.npy'); rng=np.random.default_rng(5); S=[]
    for _ in range(6000):
        P,e,T=p[rng.integers(len(p)),1:4]; P=P*math.exp(abs(rng.normal(0,.4))); w=rng.uniform(-math.pi,math.pi); x=[math.log(P),math.sqrt(e)*math.cos(w),math.sqrt(e)*math.sin(w),w-2*math.pi*T/P,math.log(rng.uniform(.1,1.2)),rng.uniform(-.12,.12),rng.uniform(-math.pi,math.pi),np.median(rv[:,1]),Z['m']]
        x[3]=(x[3]+math.pi)%(2*math.pi)-math.pi; l=lp(x); S.append((l,x))
    S.sort(key=lambda z:-z[0]); B=[]
    with Pool(12) as pool:
        R=pool.map(_f,[z[1] for z in S[:60]]); R.sort(key=lambda z:-z[0]); print(KIND,'best starts',[round(r[0],1) for r in R[:12]]); top=[r for r in R if r[0]>R[0][0]-8]
        q=[]
        while len(q)<72:
            x=np.array(top[len(q)%len(top)][1])+rng.normal(0,1e-3,9)
            if np.isfinite(lp(x)): q.append(x)
        sm=emcee.EnsembleSampler(72,9,lp,pool=pool,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.1)]); sm.run_mcmc(np.array(q),STEPS)
    C=sm.get_chain(discard=STEPS//2,thin=100,flat=True); A=np.array([lp(x,True) for x in C]); b=A[A[:,0].argmax()]; h=sm.get_chain(discard=STEPS//2); H=[np.percentile(h[a::2][:len(h)//2] if 0 else v,[16,50,84]).round(2) for a,v in ((0,np.exp(h[:len(h)//2,:,4])),(1,np.exp(h[len(h)//2:,:,4])))]
    print('##',I,KIND,'tau',int(np.max(sm.get_autocorr_time(tol=0))),'of',STEPS//2,'| m2 in halves',H,'| best logL %.2f rvchi %.1f rms %.3f m2 %.2f P %.1f'%(b[0],b[11],b[12],b[4],b[1]))
    for n,k in(('P',1),('e',2),('Tp',3),('m2',4),('i',5),('q',6),('K',7),('gamma',8),('m1',9),('a',10)): print('   ',n,np.percentile(A[:,k],[2.5,16,50,84,97.5]).round(3))
    np.save(f'wob/o_{I}_{KIND}.npy',A)
