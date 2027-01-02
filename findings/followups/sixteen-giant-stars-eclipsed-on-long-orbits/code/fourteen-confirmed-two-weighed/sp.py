"""HD 60075 and TYC 3666-1106-1: Gaia's single spectra, two stars with an own spectrum each, both swings free (also moving the same way)."""
import zipfile,io,sys,numpy as np,pandas as pd
from scipy.optimize import least_squares
from duo import nu,mean
C=299792.458
def times(k):
    o=[]
    for m in('DOUBLE','SINGLE'):r=pd.read_csv(f'd/{k}.EPOCH_PARAMETERS_RVS_{m}');r['t']=r.obs_time_rv+r.obs_time_bary_corr/8.64e13-1802.5;r['kind']=m;r['v']=r.radial_velocity_single if m=='DOUBLE' else r.radial_velocity;o.append(r)
    return pd.concat(o,ignore_index=True)
def spectra(k):
    r=times(k);z=zipfile.ZipFile(f'd/{k}.sp.zip');D={}
    for n in z.namelist():d=pd.read_csv(io.BytesIO(z.read(n)));D[int(d.transit_id[0])]=d
    r=r[[int(i) in D for i in r.transit_id]];n=1024;lg=np.linspace(np.log(847.2),np.log(871.5),n);X=[];W=[]
    for i in r.transit_id:
        d=D[int(i)];w=d.wavelength.to_numpy();f=d.flux.to_numpy();e=d.flux_error.to_numpy();q=np.isfinite(f+e)&(e>0);m=np.median(f[q]);y=np.interp(lg,np.log(w[q]),f[q]/m);x=np.linspace(-1,1,n);y=y/np.polyval(np.polyfit(x,y,3),x)-1;X.append(y*np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/40,0,1));W.append((m/np.median(e[q]))**2)
    return r,np.array(X),np.array(W),(lg[1]-lg[0])*C
def orb(q,t):
    P,T,ec,es=q[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);M0=mean((-np.pi/2-w+np.pi)%(2*np.pi)-np.pi,e);v,_=nu(2*np.pi*(t-T)/P+M0,e);return np.cos(v+w)+e*np.cos(w)
if __name__=='__main__':
    for k,P0,T0 in(('s01',531.3,1198.),('s03',221.1,1103.4)):
        r,X,W,dv=spectra(k);t=r.t.to_numpy();n=X.shape[1];F=np.fft.rfft(X,axis=1);kk=np.arange(F.shape[1]);ok=(kk>=4)&(kk<=300);F=F[:,ok];kk=kk[ok];ph=lambda v:np.exp(-2j*np.pi*np.outer(v/dv,kk)/n)
        # orbit shape
        if k=='s01':
            b=None
            for ec in(-.5,0,.5):
                for es in(-.5,0,.5):
                    f=lambda q:(q[5]+q[4]*orb(q,t)-r.v)/.5;
                    for K in(20,-20):
                        s=least_squares(f,[P0,T0,ec,es,K,55],bounds=([P0-3,T0-15,-.9,-.9,-60,30],[P0+3,T0+15,.9,.9,60,80]),loss='soft_l1',x_scale=[.5,2,.1,.1,3,1]);b=s if b is None or s.cost<b.cost else b
            q=b.x;print(k,'orbit from the listed single speeds: P %.2f T %.2f e %.3f w %.1f K %.2f g %.2f, scatter %.2f'%(q[0],q[1],np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2])),q[4],q[5],np.std(f(q))*.5))
        else:
            d=r[r.kind=='DOUBLE'];td=d.t.to_numpy();a,c=d.radial_velocity_primary.to_numpy(),d.radial_velocity_secondary.to_numpy();b=None
            def f(q):
                G=orb(q,td);m1,m2=q[5]+q[4]*G,q[5]-q[6]*G;A=np.hypot((a-m1),(c-m2));B=np.hypot((c-m1),(a-m2));return np.where(A<B,1,0)[:,None]*np.c_[a-m1,c-m2]+np.where(A<B,0,1)[:,None]*np.c_[c-m1,a-m2]
            for ec in(-.25,0,.25):
                for es in(-.25,0,.25):
                    s=least_squares(lambda q:f(q).ravel()/.4,[P0,T0,ec,es,27,-23.5,27],loss='soft_l1',x_scale=[.2,1,.05,.05,1,1,1]);b=s if b is None or s.cost<b.cost else b
            q=b.x;print(k,'orbit from both listed speeds: P %.3f T %.2f e %.4f w %.1f K1 %.2f g %.2f K2 %.2f scatter %s km/s'%(q[0],q[1],np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2])),q[4],q[5],q[6],f(q).std(0).round(2)))
        G=orb(q,t);w=W[:,None]
        def solve(K1,K2,reg=.02,dt=0):
            A1,A2=ph(K1*G),ph(-K2*G);R=reg*W.sum();a=(w*abs(A1)**2).sum(0)+R;d=(w*abs(A2)**2).sum(0)+R;b=(w*np.conj(A1)*A2).sum(0);p=(w*np.conj(A1)*F).sum(0);z=(w*np.conj(A2)*F).sum(0);D=a*d-abs(b)**2;x=(d*p-b*z)/D;y=(a*z-np.conj(b)*p)/D;return (w*abs(F-x*A1-y*A2)**2).sum(),x,y
        s2=min(solve(a,b)[0] for a in np.arange(-40,41,4.) for b in np.arange(-40,41,4.))/F.size
        KS=np.arange(-40,41,5.);Z=np.array([[solve(a,b)[0]/s2 for b in KS] for a in KS]);i=np.unravel_index(Z.argmin(),Z.shape);print(k,'spectra',len(t),'best on the grid K1 %g K2 %g'%(KS[i[0]],KS[i[1]]));print('misfit above best, rows K1, columns K2');print(pd.DataFrame((Z-Z.min()).round(0).astype(int),index=KS,columns=KS).to_string())
