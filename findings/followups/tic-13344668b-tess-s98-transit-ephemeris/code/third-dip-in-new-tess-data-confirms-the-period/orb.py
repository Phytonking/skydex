"""Orbit of TIC 13344668 from our FEROS speeds and Gaia's; period and dip time fixed by the three TESS dips; then mass, size and the stretch the dips ask for"""
import csv,sys,numpy as np
from multiprocessing import Pool
P,T0=141.45689,4274.18364
R=[r for r in csv.DictReader(open('fer.csv')) if float(r['snr'])>1.55 and abs(float(r['v']))<8]; c=lambda k:np.array([float(r[k]) for r in R])
g=[r for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE.out')) if r['rv_validity_flag']=='true']; G=dict(t=np.array([float(r['obs_time_rv'])-1802.5 for r in g]),v=np.array([float(r['radial_velocity']) for r in g]),e=np.array([float(r['radial_velocity_error']) for r in g]),j=0)
S=dict(t=c('t'),v=c('v'),e=c('e'),j=1); RAW=dict(S,v=c('v')+c('zero')); HI={k:(v[c('snr')>8] if k!='j' else 1) for k,v in S.items()}
EC=np.arange(0,.96,.01); WW=np.arange(0,360,3); JT=np.geomspace(.01,.8,16)
def base(t,e,w):
    w=np.radians(w); nu=np.pi/2-w; Ea=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2)); M=2*np.pi*(t-T0)/P+Ea-e*np.sin(Ea); M=(M+np.pi)%(2*np.pi)-np.pi; A=M+e*np.sign(M)*.85
    for _ in range(30): A=A-(A-e*np.sin(A)-M)/(1-e*np.cos(A))
    return np.cos(2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2))+w)+e*np.cos(w)
def post(a,N=20000):
    sets,prior,sd=a; L=[];K=[];Q=[]
    for e in EC:
        for w in WW:
            B=[base(s['t'],e,w) for s in sets]; pr=0 if not prior else -.5*prior(e,w)
            for j in (JT if sets[0]['j'] else [0]):
                n=1+len(sets); A=np.zeros((n,n)); b=np.zeros(n); yy=ll=0
                for i,s in enumerate(sets): W=1/(s['e']**2+(j*j if s['j'] else 0)); X=np.zeros((len(W),n)); X[:,0]=B[i]; X[:,i+1]=1; A+=(X*W[:,None]).T@X; b+=(X*W[:,None]).T@s['v']; yy+=(s['v']**2*W).sum(); ll+=.5*np.log(W).sum()
                z=np.linalg.solve(A,b); C=np.linalg.inv(A); L.append(ll-.5*(yy-b@z)+.5*np.log(np.linalg.det(C))+pr); K.append((z[0],np.sqrt(C[0,0]),z[1])); Q.append((e,w,j))
    L=np.array(L);K=np.array(K);Q=np.array(Q); p=np.exp(L-L.max())*(K[:,0]>0); r=np.random.default_rng(sd); i=r.choice(len(L),N,p=p/p.sum()); b=np.argmax(np.where(K[:,0]>0,L,-1e99)); return r.normal(K[i,0],K[i,1]),Q[i,0]+r.uniform(-.005,.005,N),Q[i,1]+r.uniform(-1.5,1.5,N),Q[i,2],(K[b],Q[b])
def q(x,f='%.3f'): return (f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
def mass(K,e,M=.676,eM=.03,inc=90.):
    M=np.random.default_rng(3).normal(M,eM,len(K)); f=1.036149e-7*K**3*P*np.maximum(1-e*e,1e-3)**1.5; m=np.full(len(K),.07)
    for _ in range(60): m=(f*(M+m)**2)**(1/3)/np.sin(np.radians(inc))
    return m*1047.57
def gaia(e,w): return ((e-.6057)/.0868)**2+((w-149.3)/7.38)**2
SETS={'FEROS':([S],0),'FEROS and Gaia speeds':([S,G],0),'Gaia speeds alone':([G],0),'FEROS without air zero':([RAW],0),'no air zero + Gaia speeds':([RAW,G],0),'no air zero + Gaia speeds + orbit':([RAW,G],gaia),'FEROS S/N above 8':([HI],0),'FEROS + Gaia speeds + Gaia orbit':([S,G],gaia)}
def run(n): return n,post((*SETS[n],1))
if __name__=='__main__':
    for r in csv.DictReader(open('fer.csv')): print('%.2f phase %.3f v %.2f'%(float(r['t']),((float(r['t'])-T0)/P)%1,float(r['v'])),end=' | ')
    print()
    with Pool(8) as p: O=dict(p.map(run,SETS,chunksize=1))
    for n,(K,e,w,j,b) in O.items():
        ds=(1+e*np.sin(np.radians(w)))**3/np.maximum(1-e*e,1e-3)**1.5; print('%-32s K %s km/s, stretch %s, angle %s, extra noise %.3f, mass %s Jupiters | dips should show the star denser by %s'%(n,q(K),q(e),q(w,'%.0f'),np.median(j),q(mass(K,e),'%.1f'),q(ds,'%.1f')))
    print('   K x sqrt(1-e^2):',{n:q(K*np.sqrt(np.maximum(1-e*e,0)),'%.2f') for n,(K,e,w,j,b) in O.items()}); K,e,w,j,b=O['no air zero + Gaia speeds + orbit']; np.save('d/orb.npy',np.array([K,e,w])); np.save('d/best.npy',np.r_[b[0],b[1]]); print('best',b)
    for n,s in (('FEROS',RAW),('Gaia',G)): r=s['v']-b[0][0]*base(s['t'],*b[1][:2]); r-=np.average(r,weights=1/(s['e']**2+b[1][2]**2*s['j'])); print(n,'left over %.3f km/s, chi2 %.1f for %d'%(r.std(),(r**2/(s['e']**2+b[1][2]**2*s['j'])).sum(),len(r)))
