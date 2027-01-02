"""One common spectrum for both stars, every frequency solved on its own: for which speed swing K2 of the partner do the 40 Gaia spectra fit best? Checks with planted partners and with none."""
import zipfile,io,sys,numpy as np,pandas as pd
from joint import *
C=299792.458;b=np.genfromtxt('best.csv',delimiter=',')[0]
def spectra():
    r=pd.read_csv('d/EPOCH_PARAMETERS_RVS_SINGLE');z=zipfile.ZipFile('d/sp.zip');D={}
    for n in z.namelist():d=pd.read_csv(io.BytesIO(z.read(n)));D[int(d.transit_id[0])]=d
    t=r.obs_time_rv.to_numpy()+r.obs_time_bary_corr.to_numpy()/8.64e13-1802.5;wl=d.wavelength.to_numpy();n=1024;lg=np.linspace(np.log(847.2),np.log(871.5),n);X=[];W=[]
    for i in r.transit_id:
        d=D[int(i)];f=d.flux.to_numpy();e=d.flux_error.to_numpy();k=np.isfinite(f+e)&(e>0);m=np.median(f[k]);y=np.interp(lg,np.log(wl[k]),np.clip(f[k]/m,-1,3));x=np.linspace(-1,1,n);p=np.polyfit(x,y,3);y=y/np.polyval(p,x)-1;tap=np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/40,0,1);X.append(y*tap);W.append((m/np.median(e[k]))**2)
    dv=(lg[1]-lg[0])*C;return t,np.array(X),np.array(W),dv
t,X,W,dv=spectra();n=X.shape[1];F=np.fft.rfft(X,axis=1);kk=np.arange(F.shape[1]);ok=(kk>=6)&(kk<=170);F=F[:,ok];kk=kk[ok]   # finest detail about 2.4 pixels of Gaia
noi=None
def ph(v):return np.exp(-2j*np.pi*np.outer(v/dv,kk)/n)
v1=speed(b,t);g=b[5]
def chi(F,K2,l,v1=v1):
    v2=g-(v1-g)*K2/b[4];A=(1-l)*ph(v1)+l*ph(v2);S=(W[:,None]*np.conj(A)*F).sum(0);N=(W[:,None]*abs(A)**2).sum(0);return -(abs(S)**2/N).sum(),S/N
GK=np.arange(12,62,1.);GL=np.arange(0,.46,.03)
def scan(F):return np.array([[chi(F,k,l)[0] for l in GL] for k in GK])
c0,T0_=chi(F,0,0);R0=F-ph(v1)*T0_;s2=(W[:,None]*abs(R0)**2).sum()/(R0.size-R0.shape[1])      # noise scale from the one-star fit
def best(Z):
    Z=(Z-c0_(Z))/s2;i=np.unravel_index(Z.argmin(),Z.shape);return GK[i[0]],GL[i[1]],-Z[i]
c0_=lambda Z:Z[:,0].mean()
if __name__=='__main__':
    Z=scan(F);k,l,gain=best(Z);print('best: K2 %.0f km/s, share %.2f, gain %.1f'%(k,l,gain));pr=-(Z-Z[:,0].mean())/s2;print('K2: gain at its best share | at share .21');print('  '.join('%d:%.1f(%.2f)|%.1f'%(a,q.max(),GL[q.argmax()],q[7]) for a,q in zip(GK,pr)))

    R=np.random.default_rng(int(3));l=.21;v=np.zeros(0)
    def fake(K2,l):
        A=ph(v1) if K2 is None else (1-l)*ph(v1)+l*ph(g-(v1-g)*K2/b[4]);e=np.sqrt(s2/2/W)[:,None]*(R.normal(size=F.shape)+1j*R.normal(size=F.shape));return A*T0_+e
    for K2,N in((None,60),(25.,25),(31.,25),(38.,25)):
        r=np.array([best(scan(fake(K2,l))) for q in range(N)]);print('planted',K2,'sets',N,': K2 found %.1f (16-84%%: %.0f to %.0f), share %.2f, gain median %.1f, max %.1f, 5%% %.1f'%(np.median(r[:,0]),*np.percentile(r[:,0],[16,84]),np.median(r[:,1]),np.median(r[:,2]),r[:,2].max(),np.percentile(r[:,2],5)),flush=True)
    np.savetxt('c_k2.csv',np.column_stack([GK,pr.max(1)]),delimiter=',',header='K2,gain',comments='',fmt='%.2f')
