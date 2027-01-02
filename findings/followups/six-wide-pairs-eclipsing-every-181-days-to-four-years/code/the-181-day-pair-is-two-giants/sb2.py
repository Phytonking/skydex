"""Both stars in Gaia's 45 single spectra: two moved copies of one common spectrum, every frequency solved on its own. Free: both speed swings, mean speed, share of star 2. Shape of the orbit from the light."""
import zipfile,io,sys,numpy as np,pandas as pd
from scipy.optimize import least_squares,minimize
from shape import star,full
C=299792.458
def spectra(k='a'):
    r=pd.read_csv(f'd/{k}.EPOCH_PARAMETERS_RVS_SINGLE');z=zipfile.ZipFile(f'd/{k}.sp.zip');D={}
    for n in z.namelist():d=pd.read_csv(io.BytesIO(z.read(n)));D[int(d.transit_id[0])]=d
    r=r[[int(i) in D for i in r.transit_id]];t=r.obs_time_rv.to_numpy()+r.obs_time_bary_corr.to_numpy()/8.64e13-1802.5;wl=d.wavelength.to_numpy();n=1024;lg=np.linspace(np.log(847.2),np.log(871.5),n);X=[];W=[]
    for i in r.transit_id:
        d=D[int(i)];f=d.flux.to_numpy();e=d.flux_error.to_numpy();k_=np.isfinite(f+e)&(e>0);m=np.median(f[k_]);y=np.interp(lg,np.log(wl[k_]),np.clip(f[k_]/m,-1,3));x=np.linspace(-1,1,n);y=y/np.polyval(np.polyfit(x,y,3),x)-1;X.append(y*np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/40,0,1));W.append((m/np.median(e[k_]))**2)
    return t,np.array(X),np.array(W),(lg[1]-lg[0])*C
t,X,W,dv=spectra();n=X.shape[1];F0=np.fft.rfft(X,axis=1);kk=np.arange(F0.shape[1]);ok=(kk>=6)&(kk<=190);F0=F0[:,ok];kk=kk[ok]
ph=lambda v:np.exp(-2j*np.pi*np.outer(v/dv,kk)/n)
def solve(v1,v2,l,F=F0,sel=None,two=False):
    w=W if sel is None else W*sel;A1,A2=ph(v1),ph(v2)
    if not two:
        A=(1-l)*A1+l*A2;S=(w[:,None]*np.conj(A)*F).sum(0);N=(w[:,None]*abs(A)**2).sum(0);return -(abs(S)**2/N).sum(),S/N
    a=(w[:,None]*abs(A1)**2).sum(0)+.02*w.sum();d=(w[:,None]*abs(A2)**2).sum(0)+.02*w.sum();b=(w[:,None]*np.conj(A1)*A2).sum(0);p=(w[:,None]*np.conj(A1)*F).sum(0);q=(w[:,None]*np.conj(A2)*F).sum(0);D=a*d-abs(b)**2;x=(d*p-b*q)/D;y=(a*q-np.conj(b)*p)/D;return -(np.conj(x)*p+np.conj(y)*q).real.sum(),(x,y)
s=star()
def geo(q,t):a,r,e,w=s.orb(q,t);return np.cos(a)+e*np.cos(w)
def shapes():return [full(x[1:],len(s.B)) for x in np.genfromtxt('c_shape.csv',delimiter=',')]
def grid(G,F=F0,l=.5,KS=np.arange(-50,51,5.),sel=None,T0=None):
    return np.array([[solve(a*G,-b*G,l,F,sel)[0] for b in KS] for a in KS])
def fitall(G,F=F0,x0=(28,28,.5),sel=None,two=False):
    f=lambda x:solve(x[0]*G,-x[1]*G,np.clip(x[2],.02,.98),F,sel,two)[0]/s2
    r=minimize(f,x0,method='Nelder-Mead',options=dict(xatol=.02,fatol=.02,initial_simplex=np.array([x0,[x0[0]+5,x0[1],x0[2]],[x0[0],x0[1]+5,x0[2]],[x0[0],x0[1],x0[2]+.1]])));return r
c1,T1=solve(np.zeros(len(t)),np.zeros(len(t)),0);s2=((W[:,None]*abs(F0)**2).sum()+c1)/(F0.size-F0.shape[1])
if __name__=='__main__':
    print('spectra',len(t),'km/s per step %.2f'%dv,'noise scale',round(float(s2),1));q=shapes()[0];G=geo(q,t);KS=np.arange(0,51,5.)
    Z=(c1-np.array([[solve(a*G,-b*G,.5)[0] for b in KS] for a in KS]))/s2;print('gain over a single star at rest, rows K1, columns K2 (0 to 50)');print(Z.round(0))
    Z2=(c1-np.array([solve(a*G,a*G,.5)[0] for a in np.arange(-50,51,5.)]))/s2;print('one moving star',Z2.round(0))
    for j,q in enumerate(shapes()[:4]):
        G=geo(q,t);R=[fitall(G,x0=x) for x in((28,28,.5),(35,25,.4),(25,35,.6))];r=min(R,key=lambda r:r.fun);print('shape',j,'K1 %.2f K2 %.2f share %.3f gain %.1f'%(*r.x,c1/s2-r.fun))
