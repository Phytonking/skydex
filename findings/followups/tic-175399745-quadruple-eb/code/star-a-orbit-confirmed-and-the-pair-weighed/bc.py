"""Pair B (Ba+Bb, 3.884 d) and star C, 0.37 arcsec away, share every Gaia spectrum. Lines of the star that is not at the window's centre are shifted by s*cos(scan angle - direction of C), because the spectrograph has no slit.
Phase from the TESS eclipses. Line strengths and a parabola for the level are solved exactly. Real Gaia spectra serve as templates."""
import csv,glob,numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
csv.field_size_limit(10**9);C=299792.458;P0=3.8838223;T0=3911.98788;PA=242.6;PIX=.0589;KMPIX=8.5
def broad(s,b):
    st=3.;n=max(int(b/st)+1,1)
    if b<4:return s
    v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*.4*np.sqrt(x)+.3*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):
    w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);return np.log(w[g]),broad(s[g],b)-1
def load():
    psi={r['transit_id']:np.nanmean([float(x) for x in r['scan_pos_angle'].strip('() ').split(',') if x.strip().lower() not in('nan','null','')]) for f in'BC' for r in csv.DictReader(open(f'd/{f}_EPOCH_ASTROMETRY'))};o=[]
    for f in'BC':
        V={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open(f'd/{f}_EPOCH_PARAMETERS_RVS_SINGLE'))}
        for g in glob.glob(f'd/{f}/*.csv'):
            R=[r for r in csv.DictReader(open(g)) if r['flux'] and r['flux_error']];k=R[0]['transit_id'];w,y,e=[np.array([float(r[c]) for r in R]) for c in('wavelength','flux','flux_error')];w=w*10
            m=(w>8484)&(w<8686)&np.isfinite(y)&(e>0);lw=np.log(w[m]);u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.c_[1+0*u,u,u*u]/e[m,None])[0];q=y[m]/e[m];o.append((V[k],f,np.cos(np.radians(psi[k]-PA)),(lw,1/e[m],Q,q-Q@(Q.T@q)),psi[k]))
    return sorted(o,key=lambda x:x[0])
O=load();t=np.array([o[0] for o in O]);isC=np.array([o[1]=='C' for o in O]);cs=np.array([o[2] for o in O]);D=[o[3] for o in O];psi=np.array([o[4] for o in O]);phi=((t-T0)/P0)%1;NP=sum(len(d[0]) for d in D)
def vel(x,ph=None,c=None):
    K1,K2,gB,gC,s=x;S=np.sin(2*np.pi*(phi if ph is None else ph));c=cs if c is None else c;b=np.where(isC,-s*c,0);k=np.where(isC,0,s*c);return [gB-K1*S+b,gB+K2*S+b,gC+k]
def solve(V,T,sel=None,full=False):
    n=len(V);M=np.zeros((n,n));b=np.zeros(n);yy=0;per=[]
    for j in (range(len(D)) if sel is None else sel):
        lw,W,Q,q=D[j];U=np.array([np.interp(lw-v[j]/C,*a)*W for v,a in zip(V,T)]).T;U-=Q@(Q.T@U);M+=U.T@U;b+=U.T@q;yy+=q@q;per.append((U,q)) if full else None
    a=np.linalg.solve(M+1e-9*np.eye(n),b);c=yy-b@a
    return (c,a,np.sqrt(np.diag(np.linalg.inv(M))),np.array([((q-U@a)**2).sum()/len(q) for U,q in per])) if full else (c,a)
XS=np.array([3,3,2,2,3.])
def go(a):
    x0,T,sel,fix,kw=a;fr=np.array([i for i in range(5) if i not in fix])
    def f(z):x=x0.copy();x[fr]+=z*XS[fr];return solve(vel(x,**kw),T,sel)[0]
    r=minimize(f,np.zeros(len(fr)),method='BFGS',options=dict(maxiter=60,gtol=.05));x=x0.copy();x[fr]+=r.x*XS[fr];return r.fun,x
if __name__=='__main__':
    print('spectra',len(D),'B/C',(~isC).sum(),isC.sum(),'points',NP,'level only %.0f'%sum(d[3]@d[3] for d in D),'expected shift s %.0f km/s'%(.367/PIX*KMPIX));print(np.round(np.c_[t,isC,cs,phi],2).tolist())
    J=[];L=[]
    for s in(-53,-25,0,25,53):
        for K1,K2 in((80,80),(80,110),(110,80)):
            for n in('F9','G8'):J.append((np.array([K1,K2,-25.,-25.,s]),[tpl('F9',15),tpl(n,15),tpl('F9',8)],None,(4,) if s==0 else (),{}));L.append((s,K1,K2,n))
    with Pool(9) as p:R=p.map(go,J,chunksize=1)
    for i in np.argsort([r[0] for r in R])[:12]:print(L[i],round(R[i][0],1),np.round(R[i][1],1),np.round(solve(vel(R[i][1]),J[i][1])[1],3))
    print('best with s=0',min(((r[0],np.round(r[1],1).tolist()) for l,r in zip(L,R) if l[0]==0)))
    b=min(R,key=lambda r:r[0]);np.save('bc.npy',b[1]);print('per visit chi2/n',np.round(solve(vel(b[1]),J[[r[0] for r in R].index(b[0])][1],full=True)[3],2))
