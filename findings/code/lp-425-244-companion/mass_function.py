# star A of GJ 2033: Gaia visits + 3 HARPS velocities; star B: Gaia visits alone
import json,math,sys,numpy as np,emcee; sys.path[:0]=['lib','wob']; from b import rows,O
H=[(2455516.7174939,46.1207),(2456152.9089545,49.757),(2456171.8339741,49.812)]; yr=lambda j:2000+(j-2451545)/365.25-2017.5
K0=4.740470464
def setup(i,fl,harps):
    d=O.reduce_epochs(rows(i)); return d,np.hypot(d['s'],fl),harps
def model(th,S):
    d,s,h=S; P,e,T=math.exp(th[0]),th[1],th[2]; M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); w=1/s
    for _ in range(3): r=d['y']-M@O.lsq(M,d['y'],w)[0]; w=1/s/np.sqrt(1+(r/s/3)**2)
    A=(M*w[:,None]); C=A.T@A; C[2,2]+=1/1.5**2; c=np.linalg.solve(C,A.T@(d['y']*w)+np.eye(M.shape[1])[2]*45.3/1.5**2); r=d['y']-M@c; return P,e,T,c,r,C
def mass(a,P,plx,m1):
    mf=(a/plx)**3/P**2; lo,hi=1e-5,50
    for _ in range(50):
        m=math.sqrt(lo*hi); lo,hi=(m,hi) if m**3/(m1+m)**2<mf else(lo,m)
    return m
def rvshape(t,P,e,T,TI):
    B,G,A,F=TI; E=O.kepler(2*np.pi*(((t-T)/P)%1),e); nu=2*np.arctan2(math.sqrt(1+e)*np.sin(E/2),math.sqrt(1-e)*np.cos(E/2)); w=(math.atan2(B-F,A+G)+math.atan2(-B-F,A-G))/2; return np.cos(nu+w)+e*math.cos(w)
def lp(th,S,full=False):
    if not(math.log(1)<th[0]<math.log(60) and 0<=th[1]<.95 and abs(th[2])<math.exp(th[0])*.5+.01): return -np.inf
    P,e,T,c,r,C=model(th,S); s=S[1]; l=-.5*np.sum(9*np.log1p((r/s)**2/9))-.5*((c[2]-45.3)/1.5)**2-th[0]
    a,inc=O.campbell(*c[-4:]); 
    if S[2]:
        K,g,=th[3],th[4]; t=np.array([yr(j) for j,_ in H]); v=np.array([x for _,x in H]); f=rvshape(t,P,e,T,c[-4:]); l+=-.5*np.sum(((v-g-K*f)/.03)**2)-.5*((g-46.5)/1.)**2
    if not np.isfinite(l): return -np.inf
    return (l,P,e,T,a,inc,c[2]) if full else l
if __name__=='__main__':
    from multiprocessing import Pool
    for nm,i,fl,h,starts,m1 in(('B','3177244255271333248',.18,False,[(14,.71,-.03),(11,.6,-.06),(20,.78,-.05)],.43),('A','3177244255271333376',.35,True,[(5.64,.8,2.71),(6.4,.26,2.45),(7.7,.17,2.6),(5,.54,2.4),(5.5,.5,2.6)],.53)):
        S=setup(i,fl,h); rng=np.random.default_rng(1); p=[]
        while len(p)<48:
            P,e,T=starts[rng.integers(len(starts))]; q=[math.log(P)+rng.normal(0,.02),np.clip(e+rng.normal(0,.02),.01,.94),T+rng.normal(0,.03)]
            if h: q+=[rng.normal(0,4),46.5+rng.normal(0,.5)]
            if abs(q[2])>=math.exp(q[0])*.5: q[2]-=math.copysign(math.exp(q[0]),q[2])
            if np.isfinite(lp(q,S)): p.append(q)
        with Pool(12) as pool:
            sm=emcee.EnsembleSampler(48,len(p[0]),lp,args=(S,),pool=pool,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); sm.run_mcmc(np.array(p),5000)
        X=sm.get_chain(discard=2000,thin=15,flat=True); Q=[lp(x,S,True) for x in X]; A=np.array(Q); out={'P':A[:,1],'e':A[:,2],'Tp':A[:,3]+2017.5,'a':A[:,4],'incl':A[:,5],'plx':A[:,6],'m2 if dark':np.array([mass(q[4],q[1],q[6],m1*1) for q in Q])}
        if h:
            K=np.abs(X[:,3]); mv=[]
            for q,k in zip(Q,K): 
                a1=k*q[1]*math.sqrt(1-q[2]**2)/(2*math.pi*K0)/max(math.sin(math.radians(q[5])),.01); mv.append(mass(a1,q[1],1,m1))
            out.update(K=K,gamma=X[:,4],m2_from_velocity=np.array(mv))
        print(nm,'accept',round(float(np.mean(sm.acceptance_fraction)),2),'best lnL',A[:,0].max(),'tau',np.round(sm.get_autocorr_time(tol=0),0))
        for k,v in out.items(): print('  ',k,np.round(np.percentile(v,[2.5,16,50,84,97.5]),3))
        np.save(f'wob/post_{nm}.npy',np.column_stack(list(out.values())))
