# joint fit of Gaia visits and Gaia single-visit velocities (+ GALAH). dil = a_light/a_star (1 if the companion gives no light)
import sys,csv,json,math,numpy as np,emcee; sys.path[:0]=['lib','wob','hvy']; import orbit as O; from f import mass,rvshape; from b import rows,rob; from multiprocessing import Pool
AUY=4.740470
def load(i,extra=()):
    R={}
    for r in csv.DictReader(open(f'wob/rv/{i}.EPOCH_PARAMETERS_RVS_SINGLE')):
        if r['rv_validity_flag']=='true': R[r['transit_id']]=(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error']))
    return np.array(sorted(R.values())+list(extra))
def model(th,d,s,rv,free,full=False):
    lnP,e,T,g,q=th[:5]; TI=np.array(th[5:9]) # B,G,A,F mas
    if not(math.log(2)<lnP<math.log(200) and 0<=e<.95 and abs(T)<math.exp(lnP)*.5+.01 and (.2<q<1.6)): return -np.inf
    P=math.exp(lnP); oc=O.orbit_cols(d,P,e,T)@TI; B=O.base(d,1); y=d['y']-oc; w=1/s
    for _ in range(3): r=y-B@O.lsq(B,y,w)[0]; w=1/s/np.sqrt(1+(r/s/3)**2)
    c=O.lsq(B,y,w)[0]; r=y-B@c; a,inc=O.campbell(*TI); K=2*math.pi*(a/c[2]/q)*math.sin(math.radians(inc))/P/math.sqrt(1-e*e)*AUY
    v=g+K*rvshape(rv[:,0],P,e,T,TI)*SG; z=(rv[:,1]-v)/rv[:,2]
    l=-.5*np.sum(9*np.log1p((r/s)**2/9))-.5*np.sum(5*np.log1p(z**2/5))-2*math.log(a) -(0 if free else .5*((q-1)/.001)**2)
    return (l,P,e,T,a,inc,c[2],q,K,g,float(np.sum(z**2)),float(np.sqrt(np.mean(r**2)))) if full else (l if np.isfinite(l) else -np.inf)
def start(i,d,s,rv,n):
    global SG
    p=np.load(f'wob/post_{i}.npy'); rng=np.random.default_rng(3); out=[]
    for sg in(1,-1):
        SG=sg
        for k in rng.integers(0,len(p),400):
            P,e,T=p[k,1:4]; M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); TI=rob(M,d['y'],s)[0][-4:]; th=np.r_[math.log(P),e,T,np.median(rv[:,1]),1,TI]
            a=model(th,d,s,rv,False,True)
            if a==-np.inf: continue
            sh=a[8]*rvshape(rv[:,0],P,e,T,TI)*sg; th[3]=np.average(rv[:,1]-sh,weights=rv[:,2]**-2); out.append((model(th,d,s,rv,False),sg,th))
    out.sort(key=lambda z:-z[0]); b={sg:max([o[0] for o in out if o[1]==sg]) for sg in(1,-1)}; print('best start by sign of node',b); SG=out[0][1]; return [o[2] for o in out if o[1]==SG][:n]
def run(i,d,fl,rv,ms,free,N=9000,lab=''):
    s=np.hypot(d['s'],fl); S=start(i,d,s,rv,64); rng=np.random.default_rng(4); p=[]
    while len(p)<64:
        x=S[len(p)%len(S)]*(1+rng.normal(0,1e-3,9)); x[4]=1+rng.normal(0,.05 if free else 1e-3)
        if np.isfinite(model(x,d,s,rv,free)): p.append(x)
    with Pool(12) as pool:
        sm=emcee.EnsembleSampler(64,9,model,args=(d,s,rv,free),pool=pool,moves=[(emcee.moves.DEMove(),.75),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.15)]); sm.run_mcmc(np.array(p),N)
    C=sm.get_chain(discard=N//2,thin=40,flat=True); A=np.array([model(x,d,s,rv,free,True) for x in C]); m=np.array([mass(q[4]/q[7],q[1],q[6],ms) for q in A]); b=A[A[:,0].argmax()]
    print('##',i,lab,'visits',len(d['t']),'velocities',len(rv),'tau',int(np.max(sm.get_autocorr_time(tol=0))),'best: rv chi2 %.1f, rms mas %.3f'%(b[10],b[11]))
    for n,k in(('P',1),('e',2),('Tp',3),('a_light',4),('i',5),('plx',6),('dil',7),('K',8),('gamma',9)): print('   ',n,(np.percentile(A[:,k],[2.5,16,50,84,97.5])+(2017.5 if n=='Tp' else 0)).round(3))
    print('    m2',np.percentile(m,[2.5,16,50,84,97.5]).round(3)); sys.stdout.flush(); return A,m,C,b
if __name__=='__main__':
    Z={z['id']:z for z in json.load(open('wob/b.json'))}; i=sys.argv[1]; z=Z[i]; X=[(2018.972-2017.5,7.878,.5)] if i.startswith('5221') else []
    d=O.reduce_epochs(rows(i)); rv=load(i,X); w=rv[:,2]**-2; c0=np.sum(w*(rv[:,1]-np.sum(w*rv[:,1])/w.sum())**2); pf=np.polyfit(rv[:,0],rv[:,1],1,w=1/rv[:,2]); print('constant velocity chi2 %.1f, line %.1f (slope %.2f), n %d'%(c0,np.sum(w*(rv[:,1]-np.polyval(pf,rv[:,0]))**2),pf[0],len(rv)))
    A,m,C,b=run(i,d,z['fl'],rv,z['m'],False,lab='dark'); np.save(f'wob/joint_{i}.npy',np.column_stack([A,m,C]))
    run(i,d,z['fl'],rv,z['m'],True,lab='light free')
