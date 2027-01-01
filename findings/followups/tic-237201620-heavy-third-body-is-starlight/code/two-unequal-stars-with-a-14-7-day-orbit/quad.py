"""Direct fit of the single Gaia DR4 spectra of TIC 237201620 with real template stars. Stars A and B circle each other (period P) and share the third body's 4.7-year motion; C and D are the eclipsing pair, moving the other way, at the phase the TESS eclipses give. Line strengths and a parabola for the level of each spectrum are solved for exactly."""
import numpy as np,csv,sys
from sp import load,kep
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d
C=299792.458;P1=.44299702
WO=(1729.,.246,np.radians(119.3),2459444.-2457000)
def wide(t,K=1.):P,e,w,T=WO;return kep(t,P,e,w,T,K)
def light(t):
    P,e,w,T=WO;M=2*np.pi*(((t-T)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return (np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w)   # r sin(nu+w)/a
def clock():
    R=[r for r in csv.DictReader(open('entry/eclipse_times.csv')) if int(r['sector']) not in(80,85)];n=np.array([float(r['cycle']) for r in R]);T=np.array([float(r['bjd_tdb']) for r in R])-2457000
    X=np.c_[1+0*n,n,light(T)];k=np.linalg.lstsq(X,T,rcond=None)[0];return k,np.std(T-X@k)*86400
K,rs=clock()
def phase(t):return ((t-K[0]-K[2]*light(t))/K[1])%1
def broad(s,b):
    st=3.;n=max(int(b/st)+1,1)
    if b<4:return s
    v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*.4*np.sqrt(x)+.3*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):
    w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);return np.log(w[g]),broad(s[g],b)-1
O=[o for o in load() if o[3]=='true' or np.isfinite(o[1])]
t=np.array([o[0] for o in O])+936.875
D=[]
for o in O:
    w,y,e=o[4:7];m=(w>8484)&(w<8686)&np.isfinite(y)&(e>0);lw=np.log(w[m]);u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.c_[1+0*u,u,u*u]/e[m,None])[0];q=y[m]/e[m];D.append((lw,1/e[m],Q,q-Q@(Q.T@q)))
wv=wide(t)
def inner(t,P,e,w,T):return kep(t,P,e,w,T,1.)
def solve(V,T,full=False,sel=None,share=False):
    """V list of speeds, T list of templates -> chi2, line strengths"""
    n=len(V);M=np.zeros((n,n));b=np.zeros(n);yy=0;per=[]
    for j in (range(len(D)) if sel is None else sel):
        lw,W,Q,q=D[j];U=np.array([np.interp(lw-v[j]/C,*a)*W for v,a in zip(V,T)]).T;U-=Q@(Q.T@U);M+=U.T@U;b+=U.T@q;yy+=q@q
        if full:per.append((U,q))
    try:a=np.linalg.solve(M,b)
    except Exception:a=np.zeros(n)
    c=yy-b@a
    if full:return c,a,np.sqrt(np.diag(np.linalg.inv(M))),np.array([((q-U@a)**2).sum() for U,q in per])
    return c,a
if __name__=='__main__':
    print(len(t),'clock',K,'scatter s',rs,'light-time amplitude s',K[2]*86400,'pixels',sum(len(d[0]) for d in D),'chi2 level only',sum(d[3]@d[3] for d in D))
    p=np.load('ecc.npy');I=inner(t,p[0],p[1],p[2],p[3]);print('median S/N',np.median([np.median(d[1]) for d in D]))
    for n in('F5','F7','F9','G2','G8'):
        for b in(0,15,30,60):
            c,a=solve([p[4]*I+p[6]*wv+p[5]],[tpl(n,b)]);c0,a0=solve([0*t+p[5]],[tpl(n,b)]);print(n,b,'one star: chi2 %.1f strength %.3f ; still %.1f'%(c,a[0],c0))
