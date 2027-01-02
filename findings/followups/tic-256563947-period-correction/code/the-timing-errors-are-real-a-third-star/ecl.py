"""TIC 256563947: time and depth of every eclipse from the TESS images (own aperture sums, own clock correction).
One mirror-symmetric mean shape per kind of eclipse; each eclipse gets its own shift, level, slope and depth."""
import glob,pickle,sys,warnings,numpy as np
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore')
RA,DE,P,T0=299.8352411,64.2798394,15.681331,1691.02179;PH2=.3412;HW=.34   # half width in days
SS=[int(x) for x in open('sec.txt').read().split()]
def raw(a):
    s,rad=a;h=fits.open(glob.glob(f'd/t/tic/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float)
    g=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g]
    if len(t)<300:return s,rad,None
    I=np.median(F,0);x,y=WCS(h[2].header).all_world2pix(RA,DE,0);yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<rad;sky=I<np.percentile(I,15);b=np.median(F[:,sky],1)
    tc=t-c+corr(t-c+2457000,RA,DE);f=F[:,m].sum(1)-b*m.sum();dt=np.median(np.diff(t));k=max(1,int(round(1800/86400/dt)))
    if k>1:
        q=np.floor((t-t[0])/(k*dt)).astype(int);u,i,N=np.unique(q,return_inverse=True,return_counts=True);z=N>=k*.3;tc,f,b=[(np.bincount(i,v)/N)[z] for v in(tc,f,b)]
    return s,rad,(tc,f/np.median(f),b,float(np.median((corr(t-c+2457000,RA,DE)-c)*1440)))
def shape(x,kn):
    i=np.clip(np.searchsorted(kn,x)-1,0,len(kn)-2);w=(x-kn[i])/(kn[i+1]-kn[i]);A=np.zeros((len(x),len(kn)));k=np.arange(len(x));A[k,i]=1-w;A[k,i+1]=w;return A
def timing(D,kind,cut=.55):
    W=[]
    for s,(t,f,b,_) in D.items():
        n0=(t-T0)/P-(PH2 if kind else 0)
        for e in np.unique(np.round(n0)):
            c=T0+(e+(PH2 if kind else 0))*P;k=abs(t-c)<cut
            if k.sum()<.85*2*cut*48 or (abs(t[k]-c)<.2).sum()<16:continue
            W.append((s,int(e),t[k],f[k],c))
    sh=np.zeros(len(W));C=np.array([[np.percentile(w[3],90),0,.1+.25*(kind==0)] for w in W]);kn=np.r_[np.linspace(0,HW,14),HW*1.25]
    for it in range(40):
        X=np.concatenate([abs(w[2]-w[4]-d) for w,d in zip(W,sh)]);Y=np.concatenate([(w[3]/(c[0]*(1+c[1]*(w[2]-w[4])))-1)/c[2] for w,c in zip(W,C)]);wt=np.concatenate([np.full(len(w[2]),c[2]) for w,c in zip(W,C)]);A=shape(np.minimum(X,kn[-1]),kn);ok=np.ones(len(X),bool)
        for _ in range(3):
            G=A[ok]*wt[ok,None];T=np.linalg.solve(G.T@G+1e-9*np.eye(len(kn)),G.T@(Y*wt)[ok]);r=(Y-A@T)*wt;ok=abs(r)<5*1.48*np.median(abs(r))
        T-=T[-2:].mean();T/=-T[0];R=[]
        for i,w in enumerate(W):
            u=w[2]-w[4];x=u-sh[i];m=np.interp(np.minimum(abs(x),kn[-1]),kn,T);h=.006;dm=-(np.interp(np.minimum(abs(x+h),kn[-1]),kn,T)-np.interp(np.minimum(abs(x-h),kn[-1]),kn,T))/(2*h);M=np.c_[np.ones(len(u)),u,m,dm];g=np.ones(len(u),bool)
            for _ in range(3):
                q=np.linalg.lstsq(M[g],w[3][g],rcond=None)[0];r=w[3]-M@q;sd=1.48*np.median(abs(r[g]));g=abs(r)<5*max(sd,1e-5)
            C[i]=[q[0],q[1]/q[0],max(q[2]/q[0],.01)];sh[i]=np.clip(sh[i]+np.clip(q[3]/max(q[2],1e-3),-.01,.01),-.08,.08);R.append((w[0],w[1],w[4]+sh[i],sh[i]*1440,r[g].std(ddof=4)*np.linalg.inv(M[g].T@M[g])[3,3]**.5/max(q[2],1e-3)*1440,C[i][2],r[g].std()))
    return R,T
if __name__=='__main__':
    O={}
    with Pool(8) as p:
        Q=p.map(raw,[(s,r) for r in(1.5,2.2) for s in SS],1)
    for rad in(1.5,2.2):
        D={s:z for s,r,z in Q if r==rad and z is not None}
        if rad==1.5:print('our clock minus archive clock, minutes:',' '.join('%d:%.2f'%(s,z[3]) for s,z in D.items()))
        for kind in(0,1):O[rad,kind]=timing(D,kind)[0]
    pickle.dump(O,open('ecl.pkl','wb'))
    for kind in(0,1):
        print(('main','second')[kind],'(sector, minutes late, error, light lost; then same with a wider aperture)')
        B={(r[0],r[1]):r for r in O[2.2,kind]}
        for r in O[1.5,kind]:
            q=B.get((r[0],r[1]));print('  %d n%d %+.1f +- %.1f %.3f'%(r[0],r[1],r[3],r[4],r[5]),'| %+.1f %.3f'%(q[3],q[5]) if q else '')
