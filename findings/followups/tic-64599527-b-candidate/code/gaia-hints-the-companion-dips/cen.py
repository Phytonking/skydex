"""Where on the sky does the TESS dip sit? Every pixel's own dip is measured and compared with the star's picture shifted towards B."""
import glob,sys,re,warnings,numpy as np
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore')
P,T0=3.23208029,3700.696587;RA,DE=107.039185,-25.169002;PA,SEP=np.radians(344.23),1.635
def load(s):
    f=glob.glob(f'd/tc/{s}/*.fits')[0];h=fits.open(f);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);g=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2))&(np.nansum(F,(1,2))>0)
    t,c,F=t[g],c[g],F[g];t=t-c+corr(t-c+2457000,RA,DE);I=np.median(F,0);bg=np.argsort(I.ravel())[:40];b=np.median(F.reshape(len(F),-1)[:,bg],1);F=F-b[:,None,None]
    w=WCS(h[2].header);x,y=w.all_world2pix(RA,DE,0);x2,y2=w.all_world2pix(RA,DE+1/3600,0);x3,y3=w.all_world2pix(RA+1/3600/np.cos(np.radians(DE)),DE,0);N=np.array([x2-x,y2-y]);E=np.array([x3-x,y3-y])   # pixels per arcsec
    return t,F,b,np.array([x,y]),np.array([E,N])
def shape(h,T=.90):return np.clip((T/2-abs(h))/(T/4),0,1)                     # flat middle half, sloping edges
def windows(t,F,t0,half=5.,bin_=True):
    """local straight-line/curve trend under every dip; returns per-pixel dip depth and its noise, added over the dips"""
    dt=np.median(np.diff(t))*24;E=np.round((t-t0)/P);num=den=0;n=0;res=[]
    for e in np.unique(E):
        h=(t-t0-e*P)*24;m=abs(h)<half;
        if m.sum()<.75*2*half/dt or (abs(h[m])<.35).sum()<max(1,.5*.7/dt):continue
        h=h[m];sub=np.mean([shape(h+u) for u in np.linspace(-.5,.5,7)*dt],0);Y=F[m].reshape(m.sum(),-1);tot=Y[:,CORE].sum(1);o=sub==0
        r=tot/np.polyval(np.polyfit(h[o],tot[o],3),h)-1;s=1.48*np.median(abs(r[o]-np.median(r[o])));k=abs(r+.001*sub)<5*s;h,sub,Y=h[k],sub[k],Y[k]
        A=np.c_[sub,np.vander(h/half,4)];Q=np.linalg.pinv(A);d=-(Q@Y)[0];v=(Q[0]**2).sum();num=num+d/v;den+=1/v;n+=1;res.append(((Y-A@(Q@Y))**2).sum(0)/(len(h)-5))
    return num/den,np.sqrt(np.mean(res,0)/den),n
CORE=None
def setup(s):
    global CORE
    t,F,b,xy,J=load(s);I=np.median(F,0);yy,xx=np.mgrid[:I.shape[0],:I.shape[1]];CORE=(np.hypot(xx-xy[0],yy-xy[1])<2.6).ravel();return t,F,I,xy,J
def place(D,S,I,J):
    """dip picture = depth x star picture moved by (east, north) arcsec; straight least squares"""
    gy,gx=np.gradient(I);GE=-(gx*J[0][0]+gy*J[0][1]);GN=-(gx*J[1][0]+gy*J[1][1]);M=np.c_[I.ravel(),GE.ravel(),GN.ravel()][CORE];w=1/S[CORE];A=M*w[:,None];C=np.linalg.inv(A.T@A);p=C@(A.T@(D[CORE]*w));dep=p[0];off=p[1:]/dep;cov=C[1:,1:]/dep**2;u=np.array([np.sin(PA),np.cos(PA)]);return dep,np.sqrt(C[0,0]),off@u,np.sqrt(u@cov@u),off@np.array([-u[1],u[0]])
def job(s):
    t,F,I,xy,J=setup(s);D,S,n=windows(t,F,T0);r=place(D,S,I,J);rng=np.random.default_rng(s);out=[]
    gy,gx=np.gradient(I)
    for where in(0.,SEP):
        u=where*np.array([np.sin(PA),np.cos(PA)]);I2=I-(gx*(u@J[:,0])+gy*(u@J[:,1]))
        for k in range(40):
            ph=rng.uniform(.06,.94)*P;t0=T0+ph;dt=np.median(np.diff(t))*24;h=((t-t0+P/2)%P-P/2)*24;hr=((t-T0+P/2)%P-P/2)*24;q=abs(hr)>.55;sub=np.mean([shape(h+v) for v in np.linspace(-.5,.5,7)*dt],0);G=F[q]-r[0]*sub[q,None,None]*I2;D2,S2,n2=windows(t[q],G,t0);z=place(D2,S2,I,J);out.append((where,*z))
    return s,n,r,np.array(out)
if __name__=='__main__':
    SS=[7,33,34,87,88,109,110,111]
    with Pool(8) as p:R=p.map(job,SS,1)
    W=V=0;ok=[]
    for s,n,r,o in R:
        a=o[o[:,0]==0];b=o[o[:,0]>0];sd=np.sqrt((a[:,3].var()+b[:,3].var())/2)
        print('sector %3d dips %d depth %4.0f +- %3.0f ppm | towards B %+5.2f +- %.2f arcsec (formal), sideways %+.2f | planted on A: %+.2f +- %.2f, on B (1.64): %+.2f +- %.2f'%(s,n,1e6*r[0],1e6*r[1],r[2],r[3],r[4],np.median(a[:,3]),a[:,3].std(),np.median(b[:,3]),b[:,3].std()),flush=True)
        W+=r[2]/sd**2;V+=1/sd**2
    print('all: dip is %.2f +- %.2f arcsec from A towards B (B is at 1.64)'%(W/V,V**-.5));np.save('cen.npy',np.array([(s,n,*r) for s,n,r,_ in R]))
