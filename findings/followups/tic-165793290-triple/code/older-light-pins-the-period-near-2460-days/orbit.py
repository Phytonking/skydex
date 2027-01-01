"""Third-star orbit from the eclipse clock alone (light delay): TESS times, then ZTF light, then Gaia light added. No Gaia positions, no masses, no speeds used. The entry's own draws are judged on ZTF, which they never saw"""
import pickle,csv,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from times import ecl
Q,R,G,T0,P=pickle.load(open('d/times.pkl','rb')); G={g[0]:g for g in G}
tt=np.array([r[2] for r in R]); oc=np.array([r[3] for r in R]); od=np.array([r[1]%2 for r in R]); er=np.hypot([r[4] for r in R],.2); yr=lambda t:2014.9377+t/365.25
def nu(t,Po,e,tp):
    M=2*np.pi*((t-tp)/Po%1); E=M+e*np.sin(M)
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def delay(t,Po,e,tp): n=nu(t,Po,e,tp); r=(1-e*e)/(1+e*np.cos(n)); return r*np.sin(n),r*np.cos(n)   # two columns: A cos w, A sin w
# light points inside eclipses, as a function of the clock
def near(name):
    n,t,f,s,k,x=G[name]; w=abs(x)<.11; return t[w],f[w],(s if name!='Gaia G' else .004),k[w]%2,x[w]
LG={n:near(n) for n in('ZTF g','ZTF r','Gaia G')}
def lres(name,ocf,d):
    t,f,s,q,x=LG[name]; y=x-ocf/1440; return (f-1+np.where(q==0,d[0]*ecl(y,*Q[0]),d[1]*ecl(y,*Q[1])))/s
def fit(Po,use,e0s=(.2,.5,.7),tps=8,full=False):
    L=[n for n in('ZTF g','ZTF r','Gaia G') if n in use]; D0=dict(zip(('ZTF g','ZTF r','Gaia G'),([.42,.05],[.39,.055],[.37,.08]))); best=None
    def lin(e,tp,t): a,b=delay(t,Po,e,tp); return np.c_[a,b,np.ones(len(t)),(t-2600)/1000]
    def res(p):
        e=1/(1+np.exp(-p[0]))*.95; tp=p[1]*Po; c=p[2:6]; o=[np.r_[((oc-lin(e,tp,tt)@c-p[6]*od)/er)]]
        for i,n in enumerate(L): r=lres(n,lin(e,tp,LG[n][0])@c+p[6]*LG[n][3],p[7+2*i:9+2*i]); o.append(r)
        return np.concatenate(o)
    st=[]
    for e in e0s:
        for k in range(tps):
            tp=k/tps; A=np.c_[lin(e,tp*Po,tt),od]/er[:,None]; z,_,_,_=np.linalg.lstsq(np.r_[A,np.diag([.05,.05,.01,.01,1])],np.r_[oc/er,np.zeros(5)],rcond=None); p=np.r_[np.log(e/.95/(1-e/.95)),tp,z]; 
            for n in L: p=np.r_[p,D0[n]]
            st.append(((res(p)**2).clip(0,25).sum(),p))
    st.sort(key=lambda s:s[0])
    for c,p in st[:5]:
        o=least_squares(res,p,loss='soft_l1',f_scale=3.,x_scale=np.r_[.5,.05,5,5,5,5,.2,[.02]*(2*len(L))],max_nfev=80)
        if best is None or 2*o.cost<best[0]: best=(2*o.cost,o.x)
    return best
def job(a): Po,use=a; b=fit(Po,use); p=b[1]; e=.95/(1+np.exp(-p[0])); return Po,b[0],e,(p[1]%1)*Po,np.hypot(p[2],p[3]),np.degrees(np.arctan2(p[3],p[2]))%360,p
PP=np.r_[np.arange(1500,3000,50),np.arange(3000,6001,150)]
SETS=[('TESS alone',()),('TESS + ZTF',('ZTF g','ZTF r')),('TESS + ZTF g',('ZTF g',)),('TESS + ZTF r',('ZTF r',)),('TESS + ZTF + Gaia light',('ZTF g','ZTF r','Gaia G'))]
if __name__=='__main__':
    out={}
    with Pool(9) as p:
        for nm,use in SETS:
            r=p.map(job,[(float(x),use) for x in PP],chunksize=1); c=np.array([x[1] for x in r]); i=c.argmin(); r+=p.map(job,[(float(x),use) for x in np.arange(PP[i]-60,PP[i]+61,10)],chunksize=1); r.sort(key=lambda x:x[0]); c=np.array([x[1] for x in r]); i=c.argmin(); a=[x[0] for x in r if x[1]<c.min()+1]; b=[x[0] for x in r if x[1]<c.min()+4]; out[nm]=r
            print(f'{nm:24s} best period {r[i][0]:.0f} d (1 sigma {min(a):.0f}-{max(a):.0f}, 2 sigma {min(b):.0f}-{max(b):.0f}), stretch {r[i][2]:.2f}, delay +-{r[i][4]:.1f} min, closest BTJD {r[i][3]:.0f}, chi2 {c.min():.0f}; cost at 3000 d +{c[[x[0] for x in r].index(3000)]-c.min():.0f}, 4050 d +{c[[x[0] for x in r].index(4050)]-c.min():.0f}',flush=True)
    pickle.dump(out,open('d/orbit.pkl','wb'))
