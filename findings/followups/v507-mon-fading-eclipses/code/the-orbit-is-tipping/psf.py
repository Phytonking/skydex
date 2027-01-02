"""Light of V507 Mon alone: every Gaia star in the TESS picture is fitted with one star image; neighbours are then held at their mean light."""
import csv,glob,pickle,warnings,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from scipy.special import erf
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
from lc import RA,DE,SS
warnings.filterwarnings('ignore')
ST=[(float(r['ra']),float(r['dec']),10**(-.4*(float(r['phot_rp_mean_mag'] or r['phot_g_mean_mag'])-13))) for r in csv.DictReader(open('field.csv'))]
TI=min(range(len(ST)),key=lambda i:np.hypot((ST[i][0]-RA)*np.cos(np.radians(DE)),ST[i][1]-DE))
yy,xx=np.mgrid[:11,:11]
def img(x,y,sx,sy,c,w2,f2):
    """two round-ish Gaussians summed over sub-pixels"""
    o=0
    for dx in(-.33,0,.33):
        for dy in(-.33,0,.33):
            u,v=xx+dx-x,yy+dy-y;q=(u/sx)**2+(v/sy)**2+c*u*v;o=o+(1-f2)*np.exp(-q/2)/(sx*sy)+f2*np.exp(-q/2/w2**2)/(sx*sy*w2**2)
    return o/9/2/np.pi
def work(s):
    f=glob.glob(f'd/tc/{s}/*.fits')[0];h=fits.open(f);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);Q=np.array(d['QUALITY'])&~(2048 if s==111 else 0);g=np.isfinite(t)&(Q==0)&np.isfinite(F).all((1,2))&(np.nansum(F,(1,2))>0);t,c,F=t[g],c[g],F[g];t=t-c+corr(t-c+2457000,RA,DE)
    w=WCS(h[2].header);X=np.array([w.all_world2pix(a,b,0) for a,b,_ in ST]);B=np.array([x[2] for x in ST]);I=np.median(F,0);P0=np.c_[np.ones(121),(xx-5).ravel(),(yy-5).ravel()]
    bright=[i for i in np.argsort(-B) if -1<X[i,0]<11 and -1<X[i,1]<11][:7];bright=bright if TI in bright else bright+[TI]
    def mats(p):
        E=np.array([img(X[i,0]+p[0],X[i,1]+p[1],*p[2:]) for i in range(len(ST))]).reshape(len(ST),-1);rest=sum(B[i]*E[i] for i in range(len(ST)) if i not in bright);return E,np.c_[E[bright].T,rest,P0]
    W=1/np.sqrt(np.maximum(I.ravel(),50))
    def res(p):E,A=mats(p);z=np.linalg.lstsq(A*W[:,None],I.ravel()*W,rcond=None)[0];return (A@z-I.ravel())*W
    r=least_squares(res,[0,0,.75,.75,0,2.,.1],bounds=([-1,-1,.4,.4,-.8,1.3,0],[1,1,1.5,1.5,.8,4,.6]));E,A=mats(r.x);z=np.linalg.lstsq(A*W[:,None],I.ravel()*W,rcond=None)[0];k=bright.index(TI)
    oth=A[:,[j for j in range(len(bright)+1) if j!=k]]@z[[j for j in range(len(bright)+1) if j!=k]]
    M=np.c_[E[TI],P0];r2=np.hypot(xx-X[TI,0],yy-X[TI,1]).ravel();w2=W*(r2<4.5);y=np.linalg.pinv(M*w2[:,None])@((F.reshape(len(F),-1)-oth)*w2).T
    nb=[j for j in bright if j!=TI];return s,t,y[0],dict(fit=r.x.round(3),rms=np.sqrt(np.mean(res(r.x)**2)),target=z[k],gaia=[round(float(z[bright.index(j)]/z[k]/(B[j]/B[TI])),2) for j in nb])
if __name__=='__main__':
    with Pool(4) as p:R=p.map(work,SS,1)
    for s,t,y,i in R:print(s,len(t),'star light %.0f'%i['target'],'image',i['fit'],'| neighbours against Gaia (1 = as expected)',i['gaia'])
    pickle.dump(R,open('psf.pkl','wb'))
