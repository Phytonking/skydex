"""TESS light curves of V507 Mon in four sectors: aperture sums, slow trends taken out together with a common eclipse curve, folded on one clock."""
import glob,warnings,pickle,sys,numpy as np
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore')
P,T0=1.0790220,1204.72704;RA,DE=101.745131,1.326193;SS=[6,33,87,111]
def raw(s,rad=2.5):
    if rad==0:
        q=[x for x in pickle.load(open('psf.pkl','rb')) if x[0]==s][0];return q[1],q[2],q[2]*0
    f=glob.glob(f'd/tc/{s}/*.fits')[0];h=fits.open(f);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);g=np.isfinite(t)&((np.array(d['QUALITY'])&~(2048 if s==111 else 0))==0)&np.isfinite(F).all((1,2))&(np.nansum(F,(1,2))>0);t,c,F=t[g],c[g],F[g]
    t=t-c+corr(t-c+2457000,RA,DE);I=np.median(F,0);w=WCS(h[2].header);x,y=w.all_world2pix(RA,DE,0);yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<rad;sky=I<np.percentile(I,15);b=np.median(F[:,sky],1);return t,F[:,m].sum(1)-b*m.sum(),b
def spl(x,kn):
    """straight-line pieces between knots"""
    i=np.clip(np.searchsorted(kn,x)-1,0,len(kn)-2);f=(x-kn[i])/(kn[i+1]-kn[i]);A=np.zeros((len(x),len(kn)));k=np.arange(len(x));A[k,i]=1-f;A[k,i+1]=f;return A
NB=200
def work(a):
    s,rad=a;t,f,b=raw(s,rad);f=f/np.percentile(f,90);ph=((t-T0)/P)%1;dt=np.median(np.diff(t))
    br=np.where(np.diff(t)>.4)[0];seg=np.split(np.arange(len(t)),br+1);seg=[q for q in seg if t[q[-1]]-t[q[0]]>1.];k=np.concatenate(seg);ok=np.ones(len(t),bool);tr=np.ones(len(t))
    pk=np.linspace(0,1,NB+1);use=np.zeros(len(t),bool);use[k]=1
    for it in range(12):
        A=spl(ph,pk);A=np.c_[A[:,0]+A[:,-1],A[:,1:-1]];g=use&ok;T=np.linalg.solve(A[g].T@A[g]+1e-6*np.eye(NB),A[g].T@(f[g]/tr[g]));T/=np.percentile(T,85);m=A@T
        for q in seg:
            n=max(2,int(round((t[q[-1]]-t[q[0]])/2.5))+1);B=spl(t[q],np.linspace(t[q[0]]-1e-6,t[q[-1]]+1e-6,n))*m[q,None];z=ok[q];tr[q]=(spl(t[q],np.linspace(t[q[0]]-1e-6,t[q[-1]]+1e-6,n)))@np.linalg.lstsq(B[z],f[q][z],rcond=None)[0]
        r=f/tr-m;sd=1.48*np.median(abs(r[use]));ok=abs(r)<5*sd
    g=use&ok;return s,rad,t[g],ph[g],(f/tr)[g],sd,dt,T
if __name__=='__main__':
    with Pool(4) as p:R=p.map(work,[(s,r) for s in SS for r in(0,1.2,1.8,2.5)],1)
    pickle.dump(R,open('lc.pkl','wb'))
    for s,rad,t,ph,y,sd,dt,T in R:
        if rad==0:print('sector %d n %d middle %.1f step %.0f s scatter %.5f  dips %.4f %.4f mag'%(s,len(t),t.mean(),dt*86400,sd,-2.5*np.log10(T[[0,1,-1]].mean()),-2.5*np.log10(T[NB//2-1:NB//2+2].mean())))
