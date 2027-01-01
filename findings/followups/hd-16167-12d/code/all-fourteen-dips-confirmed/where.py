"""Where the light is missing: for every dip a curve of degree 3 plus the dip is fitted in each pixel; the picture of lost light is fitted with the star's own blur at a free place. Noise: the same pictures at other moments of the sector"""
import csv,glob,numpy as np,lc as L,dips as D
from cfg import S as CF,N
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf
st=list(csv.DictReader(open(f'd/field_{N}.csv'))); ra,de,G=[np.array([float(r[k]) for r in st]) for k in('ra','dec','phot_g_mean_mag')]; sep=np.hypot((ra-L.RA)*np.cos(np.radians(L.DE)),de-L.DE)*3600; me=sep.argmin(); yy,xx=np.mgrid[:15,:15]; H=np.zeros((3,3)); A=np.zeros(3); C=np.zeros(len(st))
psf=lambda x,y,q:(erf((xx+.5-x)/q/2**.5)-erf((xx-.5-x)/q/2**.5))*(erf((yy+.5-y)/q/2**.5)-erf((yy-.5-y)/q/2**.5))/4
for s in D.SEC:
    f=glob.glob(f'd/tc_{N}_{s}/*.fits')[0]; d=L.load(f); k=(d['q']&~2048)==0; t,F=d['t'][k],d['F'][k]; r0=np.hypot(xx-d['x0'],yy-d['y0']); M=np.median(F,0); sky=(r0>4.2)&(r0<7); sky&=M<np.percentile(M[sky],50); F=F-F[:,sky].mean(1)[:,None,None]; M=np.median(F,0); w=r0<2.6; wcs=WCS(fits.open(f)[2].header); X0,Y0=[np.array(v,float) for v in wcs.all_world2pix(ra,de,0)]
    j=np.floor(t/D.BIN).astype(int); u,i=np.unique(j,return_inverse=True); cnt=np.bincount(i); tt=np.bincount(i,t)/cnt; Y=np.array([np.bincount(i,F[:,a,b])/cnt for a in range(15) for b in range(15)]).T
    ed=np.r_[t[0],t[np.where(np.diff(t)>.3)[0]],t[np.where(np.diff(t)>.3)[0]+1],t[-1]]; ok=np.min(abs(tt[:,None]-ed[None]),1)>.04; tt,Y=tt[ok],Y[ok]
    def maps(c):
        x=tt-c; z=abs(x)<.55; h=D.DUR/2; 
        if (abs(x)<h).sum()<.8*D.DUR/D.BIN or min((z&(x<-h)).sum(),(z&(x>h)).sum())<.6*(.55-h)/D.BIN: return None
        return np.linalg.lstsq(np.c_[np.vander(x[z]/.55,4),-D.sbin(x[z])],Y[z],rcond=None)[0][-1].reshape(15,15)
    cc=[c for c in D.T0+D.P*np.arange(-10,260) if tt[0]<c<tt[-1]]; cc=[c for c in cc if maps(c) is not None]
    if not cc: continue
    U=[m for c in np.arange(tt[0],tt[-1],.15) if min(abs(c-x) for x in cc)>.45 for m in [maps(c)] if m is not None]; U=np.array([u_[w] for u_ in U]); md=np.median(U,0); q=np.sum(abs(U-md)/(1.4826*np.median(abs(U-md),0)+1),1); U=U[q<3*np.median(q)]; Cv=np.cov(U.T); V=np.linalg.inv(.6*Cv+.4*np.diag(np.diag(Cv)))
    b=least_squares(lambda q:((q[0]*psf(q[1],q[2],q[3])+q[4]-M)/(np.sqrt(np.abs(M))+.02*np.abs(M)))[w],[M.max()*2,d['x0'],d['y0'],.7,0]).x; J=np.linalg.inv(wcs.pixel_scale_matrix*3600); fl=lambda x,y:psf(x,y,b[3])[w]
    for c in cc:
        m=maps(c)[w]; h=.05; T_=fl(b[1],b[2]); gx=(fl(b[1]+h,b[2])-fl(b[1]-h,b[2]))/2/h; gy=(fl(b[1],b[2]+h)-fl(b[1],b[2]-h))/2/h; X=np.c_[T_,gx*J[0,0]+gy*J[1,0],gx*J[0,1]+gy*J[1,1]]*1e-3*b[0]; h_=X.T@V@X; a_=X.T@V@m; H+=h_; A+=a_; v=np.linalg.solve(h_,a_); e=np.sqrt(np.diag(np.linalg.inv(h_))); print('S%d: depth on the star %.0f +- %.0f ppm; lost light %.0f +- %.0f east, %.0f +- %.0f north arcsec'%(s,1e3*a_[0]/h_[0,0],1e3/h_[0,0]**.5,v[1]/v[0],e[1]/v[0],v[2]/v[0],e[2]/v[0]))
        for n in range(len(st)):
            if sep[n]<75: y=fl(X0[n]+b[1]-X0[me],Y0[n]+b[2]-Y0[me]); q=y@V@m; C[n]+=q*q/(y@V@y) if q>0 else 0
v=np.linalg.solve(H,A); E=np.linalg.inv(H); print('all: %.0f +- %.0f ppm; lost light %.1f +- %.1f arcsec east, %.1f +- %.1f north of the star'%(1e3*v[0],1e3*E[0,0]**.5,v[1]/v[0],E[1,1]**.5/v[0],v[2]/v[0],E[2,2]**.5/v[0]))
o=[n for n in np.argsort(-C) if sep[n]<75]; print('fit quality (chi2 gained):',' | '.join('%s %.0f" G %.1f: %.0f'%('THE STAR' if n==me else '',sep[n],G[n],C[n]) for n in o[:6]))
for n in np.argsort(sep)[1:7]: print('   neighbour at %.0f" would have to fade by %.0f%%'%(sep[n],100*1e-3*10**(.4*(G[n]-G[me]))))
