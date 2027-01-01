"""How heavy is the companion? All 38 faint Gaia spectra together: calcium lines that move on the transit clock. Each spectrum = level + slope - a*T(speed). Round orbit; then the same at other clocks, with spectra drawn at random, with made-up swings planted, and with stretched orbits."""
import csv,glob,numpy as np
from cfg import S as CF
C0=299792.458; g=np.arange(-250,250,1.)
info={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open('d/rv_a.csv')) if r['obs_time_rv']}
def tem(w,v,s): return sum(d*(.6*np.exp(-.5*(x/s)**2)+.4/(1+(x/s/1.2)**2)) for l,d in ((8500.35,.5),(8544.44,.8),(8664.52,.7)) for x in [(w/(l*(1+v/C0))-1)*C0])
D=[]
for f in sorted(glob.glob('d/sp/*.csv')):
    R=list(csv.DictReader(open(f))); a=np.array([(float(r['wavelength'])*10,float(r['flux']),float(r['flux_error'])) for r in R if r['flux'] and r['flux_error']]); a=a[np.isfinite(a).all(1)&(a[:,2]>0)&(a[:,0]>8475)&(a[:,0]<8690)]
    if R[0]['transit_id'] in info and len(a)>300: D.append((info[R[0]['transit_id']],a))
def curves(s,shift=None):
    X=[];M=[]
    for i,(t,a) in enumerate(D):
        w,y=a[:,0],a[:,1].copy(); md=np.median(y); q=abs(y-md)<5*1.4826*np.median(abs(y-md)); w,y=w[q],y[q]; e=1.4826*np.median(abs(y-np.median(y))); B=np.c_[np.ones(len(w)),(w-8580)/100]; Q=np.linalg.qr(B)[0]; T=np.array([tem(w,v,s) for v in g]); T=T-(T@Q)@Q.T; y=y-Q@(Q.T@y); X.append(-(T@y)/e**2*LV[i]); M.append((T*T).sum(1)/e**2*LV[i]**2)
    return np.array(X),np.array(M)
LV=np.array([1.]*len(D))
t=np.array([d[0] for d in D]); LV=np.array([max(np.median(a[:,1]),.05) for _,a in D])   # light level of each spectrum: the lines scale with it
KS=np.arange(-60,61,1.); GA=np.arange(-40,31,1.)
def like(X,M,ph,KS=KS):
    """chi2 gained for every swing K and mean speed; one common line depth"""
    n=np.arange(len(X)); o=np.zeros((len(KS),len(GA)))
    for i,K in enumerate(KS):
        v=GA[:,None]-K*ph[None]; j=np.clip(np.round(v-g[0]).astype(int),0,len(g)-1); x=X[n,j].sum(1); m=M[n,j].sum(1); o[i]=np.where(x>0,x*x/m,0)
    return o
phase=lambda off=0,P=CF['P']: np.sin(2*np.pi*((t-CF['T0'])/P-off))          # star moves toward us after the transit: v = g - K sin
def post(o): L=np.exp((o-o.max())/2).sum(1); L/=L.sum(); k=(L*KS).sum(); return k,np.sqrt((L*(KS-k)**2).sum()),L
mj=lambda K:K/28.4329e-3*(CF['M'])**(2/3)*(CF['P']/365.25)**(1/3)
def mass(K): # full two-body formula, orbit seen edge-on, in Jupiters
    m=np.linspace(0,1,20001); k=212.9*(CF['P'])**(-1/3)*m/(CF['M']+m)**(2/3); return np.interp(K,k,m)*1047.6
if __name__=='__main__':
    print(len(D),'spectra')
    for s in (15,20,25,30,40):
        X,M=curves(s); o=like(X,M,phase()); i=np.unravel_index(o.argmax(),o.shape); k,e,L=post(o); z=like(X,M,phase(),np.array([0.])); print('line width %d: lines found at %.1f sigma; no motion: speed %+.0f km/s; swing K %.1f +- %.1f, gain over no motion %.1f'%(s,o.max()**.5,GA[z[0].argmax()],k,e,o.max()-z.max()))
    X,M=curves(25); k0,e0,L=post(like(X,M,phase())); rng=np.random.default_rng(1)
    other=np.array([post(like(X,M,phase(a)))[0] for a in np.arange(.05,1,.05)]+[post(like(X,M,phase(a,P)))[0] for P in CF['P']*np.linspace(.8,1.25,12) for a in (0,.25,.5)]); print('other clocks: swing middle %.1f, scatter %.1f'%(np.median(other),other.std()))
    b=np.array([post(like(X[i],M[i],phase()[i]))[0] for i in (rng.integers(0,len(t),len(t)) for _ in range(200))]); print('spectra drawn at random: scatter %.1f'%b.std())
    c=np.cumsum(L*(KS>=0)); c/=c[-1]; up=KS[np.searchsorted(c,.95)]; E=max(e0,b.std(),other.std()); from scipy.stats import norm,truncnorm; u2=truncnorm.ppf(.95,(0-k0)/E,np.inf,k0,E); print('swing K %.1f +- %.1f (largest of the three errors %.1f); 95%% limit %.1f km/s, with the larger error %.1f km/s -> below %.0f and %.0f Jupiters (round orbit)'%(k0,e0,E,up,u2,mass(up),mass(u2)))
    for K in (12.,20.,30.): # planted: shift the curves
        X2=np.array([np.interp(g+K*p,g,x) for x,p in zip(X,phase())]); M2=np.array([np.interp(g+K*p,g,x) for x,p in zip(M,phase())]); print('planted swing +%d: found %.1f more'%(K,post(like(X2,M2,phase()))[0]-k0))
    # stretched orbits allowed by the dip length
    for e_,w in ((.2,90),(.2,-90),(.3,45),(.3,135)):
        w=np.radians(w); f0=np.pi/2-w; E0=2*np.arctan2(np.sqrt(1-e_)*np.sin(f0/2),np.sqrt(1+e_)*np.cos(f0/2)); A=2*np.pi*(t-CF['T0'])/CF['P']+E0-e_*np.sin(E0); Q=A.copy()
        for _ in range(60): Q=A+e_*np.sin(Q)
        f=2*np.arctan2(np.sqrt(1+e_)*np.sin(Q/2),np.sqrt(1-e_)*np.cos(Q/2)); k,e,_=post(like(X,M,-(np.cos(f+w)+e_*np.cos(w)))); print('stretch %.1f, direction %d: swing %.1f +- %.1f'%(e_,np.degrees(w),k,e))
