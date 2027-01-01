"""Where the light is missing: the same noise-weighted dip sum (GP weights of the star's light) for every pixel; its centre against the star, and the star against its neighbours"""
import csv,glob,pickle,numpy as np,lc as L,dips as D
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf
R={r[0]:r for r in pickle.load(open('d/scan.pkl','rb')) if r[1]=='mid'}; st=[r for r in csv.DictReader(open('stars.csv'))]; yy,xx=np.mgrid[:15,:15]; ra=np.array([float(r['ra']) for r in st]); de=np.array([float(r['dec']) for r in st]); G=np.array([float(r['phot_g_mean_mag']) for r in st]); me=np.argmin(G); sep=np.hypot((ra-L.RA)*np.cos(np.radians(L.DE)),de-L.DE)*3600; near=[i for i in range(len(st)) if sep[i]<75]; A=np.zeros(3); H=np.zeros((3,3)); C={i:0. for i in near}; print('stars within 75 arcsec:',[(round(float(sep[i]),1),round(float(G[i]),1)) for i in near])
for s in D.SEC:
    f=glob.glob(f'd/tc_w_{s}/*.fits')[0]; d=L.load(f); z=np.load(f'd/lc_{s}.npz'); r0=np.hypot(xx-d['x0'],yy-d['y0']); k=d['q']==0; t=d['t'][k]; F=d['F'][k]; sky=(r0>4.2)&(r0<7); M=np.median(F,0); sky&=M<np.percentile(M[sky],50); F=F-F[:,sky].mean(1)[:,None,None]; M=np.median(F,0)
    _,_,cs,a,g,e,p,tt,y=R[s]; j=np.floor(t/D.BIN).astype(int); idx=np.floor(tt/D.BIN).astype(int); Y=np.array([F[j==i].mean(0) for i in idx]); Kinv=np.linalg.inv(D.cov(tt,p)+4e6); ok=np.isfinite(g)
    def maps(c): m=-D.sbin(tt-c); w=m@Kinv; return np.tensordot(w/(w@m),Y,1)
    n=np.arange(-60,80); cc=[c for c in D.T0+n*D.P if tt[0]<c<tt[-1] and np.isfinite(g[np.argmin(np.abs(cs-c))])]
    far=[c for c in cs[ok][::12] if min(abs(c-x) for x in cc)>.45]; N=np.array([maps(c) for c in far]); sd=1.4826*np.median(np.abs(N-np.median(N,0)),0); w=(r0<3.3); X0,Y0=[np.array(v,float) for v in WCS(fits.open(f)[2].header).all_world2pix(ra,de,0)]
    psf=lambda x,y,q:((erf((xx+.5-x)/q/2**.5)-erf((xx-.5-x)/q/2**.5))*(erf((yy+.5-y)/q/2**.5)-erf((yy-.5-y)/q/2**.5))/4)
    b=least_squares(lambda q:((q[0]*psf(q[1],q[2],q[3])+q[4]-M)/(np.sqrt(np.abs(M))+.02*np.abs(M)))[w],[M.max()*2,d['x0'],d['y0'],.7,0]).x
    for c in cc:
        m=maps(c); ht=[]
        # noise of the star scales with its own picture: whiten with the noise maps
        U=np.array([v[w] for v in N]); Cv=np.cov(U.T)+np.diag(np.full(w.sum(),1e-3*np.median(sd[w])**2)); V=np.linalg.inv(.7*Cv+.3*np.diag(np.diag(Cv))); u=m[w]; fl=lambda X,Y:psf(X,Y,b[3])[w]
        for i in near: T_=fl(X0[i]+b[1]-X0[me],Y0[i]+b[2]-Y0[me]); q=T_@V@u/(T_@V@T_); C[i]+=(q*(T_@V@u) if q>0 else 0)
        T_=fl(b[1],b[2]); q0=T_@V@u/(T_@V@T_); ht=(q0/b[0]*1e6,1e6/b[0]/np.sqrt(T_@V@T_)); h=.05; gx=(fl(b[1]+h,b[2])-fl(b[1]-h,b[2]))/2/h; gy=(fl(b[1],b[2]+h)-fl(b[1],b[2]-h))/2/h; W_=WCS(fits.open(f)[2].header); cd=W_.pixel_scale_matrix*3600; J=np.linalg.inv(cd); ge=gx*J[0,0]+gy*J[1,0]; gn=gx*J[0,1]+gy*J[1,1]; X=np.c_[T_,ge,gn]; S_=np.diag([967e-6*b[0]]*3); X=X*(967e-6*b[0]); H+=X.T@V@X; A+=X.T@V@u; print('S%d at %.2f: depth on the star %.0f +- %.0f ppm'%(s,c,*ht))
v=np.linalg.solve(H,A); E=np.linalg.inv(H); print('all dips: strength %.2f +- %.2f of 967 ppm; missing light %.1f +- %.1f arcsec east, %.1f +- %.1f north'%(v[0],E[0,0]**.5,v[1]/v[0],E[1,1]**.5/v[0],v[2]/v[0],E[2,2]**.5/v[0])); print('fit quality gained (chi2) if the light is lost at:',' | '.join('%s%.0f arcsec G %.1f: %.0f'%('the star, ' if i==me else '',sep[i],G[i],C[i]) for i in near))
