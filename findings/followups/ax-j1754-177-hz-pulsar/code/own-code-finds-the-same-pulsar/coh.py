"""Phase-connected search: one frequency and one circular orbit for the whole observation. 64-s sums are turned back along every orbit of 15 minutes to 3 hours and added; the strongest power anywhere within 4 mHz is kept"""
import sys,numpy as np
from multiprocessing import Pool
import ev,scipy.fft as SF
B=64.; NF=2048
def amps(t,f0):
    t0=t[0]; j=((t-t0)//B).astype(int); n=j[-1]+1; ph=np.exp(-2j*np.pi*((f0*(t-t0))%1)); return np.bincount(j,ph.real,n)+1j*np.bincount(j,ph.imag,n),(np.arange(n)+.5)*B
ORB=[(b,p) for b in np.arange(0,12.1,.7) for p in (np.arange(max(1,int(np.ceil(2*np.pi*b/.9))))/max(1,int(np.ceil(2*np.pi*b/.9)))*2*np.pi)]; BE,PH=np.array(ORB).T
FR=np.fft.fftfreq(NF,B); KF=np.abs(FR)<.004
def one(a):
    z,tm,N,Ps=a; best=(0,)
    for P in Ps:
        w=2*np.pi*tm/P; M=np.exp(1j*(np.outer(BE*np.cos(PH),np.sin(w))+np.outer(BE*np.sin(PH),np.cos(w)))).astype(np.complex64); S=np.abs(SF.fft(M*z.astype(np.complex64),NF,axis=1)[:,KF])**2*2/N; i=np.unravel_index(S.argmax(),S.shape)
        if S[i]>best[0]: best=(S[i],P,BE[i[0]],PH[i[0]],FR[KF][i[1]])
    return best
def periods(T,lo=900.,hi=10800.): return T/np.arange(T/hi,T/lo,.04)
def search(t,f0,pool=None):
    z,tm=amps(t,f0); P=periods(tm[-1]); J=[(z,tm,len(t),P[i::9]) for i in range(9)]; return max((pool.map if pool else map)(one,J),key=lambda x:x[0])
def z2(t,f,P,b,ph,f0t):
    """b sin(wt+ph) is taken off the phase"""
    x=t-f0t; a=2*np.pi*((f*x)%1)-b*np.sin(2*np.pi*x/P+ph); return 2/len(t)*(np.cos(a).sum()**2+np.sin(a).sum()**2)
def refine(t,s,t0=None):
    from scipy.optimize import minimize
    t0=t[0] if t0 is None else t0; _,P,b,ph,df=s[:5]; f0=s[5]+df; T=t[-1]-t[0]; f=lambda q:-z2(t,f0+q[0]/T/6,P*(1+q[1]*P/T/20),b+q[2]*.3,ph+q[3]*.3,t0); S=np.vstack([np.zeros(4),np.eye(4)*.8]); m=minimize(f,np.zeros(4),method='Nelder-Mead',options=dict(initial_simplex=S,xatol=1e-3,fatol=1e-2,maxiter=300)); q=m.x; return -m.fun,f0+q[0]/T/6,P*(1+q[1]*P/T/20),b+q[2]*.3,ph+q[3]*.3
if __name__=='__main__':
    n=sys.argv[1]; F=float(sys.argv[2]); other=float(sys.argv[3]); K=int(sys.argv[4]); t=ev.load(n); print(n,len(t),'photons of 0.5-5 keV, %.0f s; %d orbits x %d periods x %d frequencies'%(t[-1]-t[0],len(BE),len(periods(t[-1]-t[0])),KF.sum()))
    with Pool(9) as p:
        s=search(t,F,p); print('at %.3f Hz: Z2 %.1f at P %.0f s, swing %.2f rad, offset %.2f mHz'%(F,*s[:3],s[4]*1e3)); r=refine(t,(*s,F)); print('   every photon, best point: Z2 %.1f f %.7f Hz at the first photon, P %.2f s, size %.3f light-ms'%(r[0],r[1],r[2],r[3]/2/np.pi/r[1]*1e3),flush=True); np.save(f'd/best_{n}.npy',np.r_[r,t[0]])
        s=search(t,other,p); print('at the frequency of the other star, %.3f Hz: Z2 %.1f'%(other,s[0]),flush=True)
        g=np.random.default_rng(7); o=[]
        for f in g.uniform(60,1200,K): o.append((search(t,f,p)[0],f))
        o.sort(reverse=True); print('at %d other frequencies: middle %.1f, highest'%(K,np.median([x[0] for x in o])),' '.join('%.1f (%.1f Hz)'%x for x in o[:3]))
