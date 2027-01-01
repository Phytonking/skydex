"""As shape.py with a wide grid of orbits, planted dips of planets and grazing stars, and the slow-down a star would need."""
import numpy as np;from lc import *;from shape import *;from multiprocessing import Pool
K=np.array([.022,.026,.03,.035,.04,.045,.05,.055,.06,.075,.09,.11,.15,.2,.25,.3,.4]);AR=np.array([12,16,20,24,28,32,35,38,41,44,47,50,53,56,60,65.]);TT=np.arange(-.06,.061,.02)
def mods(k):
    tab=dark(ZG,k);B=np.r_[np.linspace(0,.8,9),np.arange(.82,1+k,.01)];return np.array([[[model(k,b,ar,t0,tab) for t0 in TT] for b in B] for ar in AR]).reshape(len(AR),-1,len(HB))
def noise(a):t,r=clean(*a);return stack(t,r,T0),np.array([stack(t,r,T0+x) for x in np.linspace(1.3,P-1.3,800)])
if __name__=='__main__':
    V=[(80,'PDCSAP_FLUX'),(40,'PDCSAP_FLUX'),(20,'PDCSAP_FLUX'),(40,'SAP_FLUX')]
    with Pool(8) as p:n=p.map_async(noise,V,chunksize=1);M=p.map(mods,K,chunksize=1);NO=n.get()
    pr=((AR-49.)/4.)**2
    def prof(D,Ci,prior=True):   # best chi2 for every size
        o=[]
        for m in M:x=D@Ci@D-2*(m@(Ci@D))+np.einsum('abi,ij,abj->ab',m,Ci,m,optimize=True);x=x.min(1)+(pr if prior else 0);o.append(x)
        return np.array(o)
    for i,(v,(D,O)) in enumerate(zip(V,NO)):
        C=np.cov(O.T);C=.9*C+.1*np.diag(np.diag(C));Ci=np.linalg.inv(C);X=prof(D,Ci);F=prof(D,Ci,False);b=X.min(1);print('\n%d waves out, %s: no dip %.0f, best %.1f for %d points'%(*v,D@Ci@D,b.min(),len(D)))
        for k,x,a,f in zip(K,b,X,F):print('  body %.3f = %4.1f Earth = %.2f Suns: +%.1f (orbit %.0f) | any speed: +%.1f at orbit %.0f'%(k,k*2.09*109.1,k*2.09,x-b.min(),AR[a.argmin()],f.min()-F.min(),AR[f.argmin()]))
        if i==0:
            q=[np.interp(1,(b-b.min())[j],K[j]) for j in()];rng=np.random.default_rng(2);Q={j:np.einsum('abi,ij,abj->ab',M[j],Ci,M[j],optimize=True) for j in range(len(K))};s=lambda D:np.array([((-2*(M[j]@(Ci@D))+Q[j]).min(1)+pr).min() for j in range(len(K))])
            for nm,j in(('8 Earth radii',3),('star of 0.16 Sun radii',9),('star of 0.31 Sun radii',12),('star of 0.52 Sun radii',14)):
                m=M[j];ia=int(np.argmin(abs(AR-50)));dp=-m[ia][:,abs(HB)<3.1/24].mean(1);td=-D[abs(HB-.02)<3.1/24].mean();u=np.where(np.abs(m[ia]@np.ones(len(HB))-m[ia]@np.ones(len(HB))[::1])<1)[0];u=[c for c in range(len(dp)) if c%len(TT)==3];ib=u[int(np.argmin(abs(dp[u]-td)))] if j!=3 else min(u,key=lambda c:((D-m[ia,c])@Ci@(D-m[ia,c])));w=[]
                if j in(3,12):np.savetxt('c_small.csv' if j==3 else 'c_star.csv',np.c_[HB*24,m[ia,ib]],fmt='%.1f,%.0f',header='hours,change ppm',comments='');np.savetxt('c_fold.csv',np.c_[HB*24,D,C.diagonal()**.5],fmt='%.1f,%.0f,%.0f',header='hours,change ppm,error ppm',comments='')
                for z in rng.integers(0,len(O),150):y=s(O[z]-O.mean(0)+m[ia,ib]);w.append((y[K>=.075].min()-y[K<.05].min(),K[y.argmin()]))
                w=np.array(w);print('   planted %s (150 times): chi2 of stars above 0.15 Suns minus small bodies: median %+.0f, 2.5%% %+.0f, 97.5%% %+.0f; as high as the real dip (%+.0f) in %.1f%%; best size median %.3f'%(nm+' on a round orbit, same average loss',*np.percentile(w[:,0],[50,2.5,97.5]),b[K>=.075].min()-b[K<.05].min(),100*(w[:,0]>=b[K>=.075].min()-b[K<.05].min()).mean(),np.median(w[:,1])))
