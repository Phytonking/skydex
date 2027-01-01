"""Picture model of each sector: every Gaia star (light from Gaia's red band, bright ones free) blurred by one fitted shape, moved by one fitted shift. Then: where is the lost light, counted from the star's place in this model?
Controls: dips of the same size planted on the star, and on each close neighbour, at other moments."""
import csv,glob,sys,numpy as np,lc as L,dips as D
from cfg import S as CF,N
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf
st=[r for r in csv.DictReader(open('d/near.csv')) if r['phot_rp_mean_mag'] or r['phot_g_mean_mag']]; ra,de=[np.array([float(r[k]) for r in st]) for k in('ra','dec')]; RP=np.array([float(r['phot_rp_mean_mag'] or float(r['phot_g_mean_mag'])-.8) for r in st]); E=(ra-L.RA)*np.cos(np.radians(L.DE))*3600;NN=(de-L.DE)*3600; sep=np.hypot(E,NN); me=sep.argmin()
yy,xx=np.mgrid[:15,:15]; rel=10**(-.4*(RP-RP[me]))
def psf(x,y,sx,sy,rho,w2): # blur: two round-ish blobs with a slant
    def g(a,b,c): 
        o=np.zeros((15,15))
        for u in (-.33,0,.33):
            for v in (-.33,0,.33): X=xx+u-x;Y=yy+v-y; o+=np.exp(-(X*X/a/a+Y*Y/b/b-2*c*X*Y/a/b)/2/(1-c*c))/9/(2*np.pi*a*b*np.sqrt(1-c*c))
        return o
    return (1-w2)*g(sx,sy,rho)+w2*g(2*sx,2*sy,rho)
def prep(s):
    f=glob.glob(f'd/tc_{N}_{s}/*.fits')[0]; d=L.load(f); k=(d['q']&~2048)==0; t,F=d['t'][k],d['F'][k]; M=np.median(F,0); wcs=WCS(fits.open(f)[2].header); X0,Y0=[np.array(v,float) for v in wcs.all_world2pix(ra,de,0)]; r0=np.hypot(xx-d['x0'],yy-d['y0']); w=r0<5.2; free=[i for i in range(len(st)) if RP[i]<16.9 and np.hypot(X0[i]-d['x0'],Y0[i]-d['y0'])<7.5]; rest=[i for i in range(len(st)) if i not in free and np.hypot(X0[i]-d['x0'],Y0[i]-d['y0'])<8]
    def design(q): P=lambda i:psf(X0[i]+q[0],Y0[i]+q[1],*q[2:]); return np.stack([P(i)[w] for i in free]+[sum(rel[i]*P(i)[w] for i in rest)]+[np.ones(w.sum()),(xx-d['x0'])[w],(yy-d['y0'])[w]],1)
    sg=np.sqrt(np.abs(M)/30+(.02*(M-M.min()))**2)[w]
    def res(q): A=design(q)/sg[:,None]; c=np.linalg.lstsq(A,M[w]/sg,rcond=None)[0]; return A@c-M[w]/sg
    b=least_squares(res,[0,0,.75,.75,0,.1],bounds=([-1,-1,.4,.4,-.6,0],[1,1,1.5,1.5,.6,.5])); q=b.x; A=design(q)/sg[:,None]; c=np.linalg.lstsq(A,M[w]/sg,rcond=None)[0]; fme=c[free.index(me)]
    j=np.floor(t/D.BIN).astype(int); u,i=np.unique(j,return_inverse=True); cnt=np.bincount(i); tt=np.bincount(i,t)/cnt; Y=np.array([np.bincount(i,F[:,a,b_])/cnt for a in range(15) for b_ in range(15)]).T; g=np.where(np.diff(t)>.3)[0]; ed=np.r_[t[0],t[g],t[g+1],t[-1]]; ok=np.min(abs(tt[:,None]-ed[None]),1)>.04
    return dict(s=s,t=tt[ok],Y=Y[ok],X0=X0+q[0],Y0=Y0+q[1],q=q,f=fme,J=np.linalg.inv(wcs.pixel_scale_matrix*3600),res=np.std(res(q)),wcs=(d['x0'],d['y0']),mags={i:-2.5*np.log10(c[n]/fme)+RP[me]-RP[i] for n,i in enumerate(free)})
def maps(S,c,half=.55):
    x=S['t']-c; z=abs(x)<half; h=D.DUR/2
    if (abs(x)<h).sum()<.8*D.DUR/D.BIN or min((z&(x<-h)).sum(),(z&(x>h)).sum())<.6*(half-h)/D.BIN: return None
    Y=S['Y'][z]; A=np.c_[np.vander(x[z]/half,4),-D.sbin(x[z])]; return np.linalg.lstsq(A,Y,rcond=None)[0][-1].reshape(15,15)
def sector(s):
    S=prep(s); w=np.hypot(xx-S['X0'][me],yy-S['Y0'][me])<3.2; cc=[c for c in D.T0+D.P*np.arange(-3,300) if S['t'][0]<c<S['t'][-1]]; R=[m for m in (maps(S,c) for c in cc) if m is not None]
    sky=(~w)&(np.hypot(xx-S['X0'][me],yy-S['Y0'][me])<6)
    U=[m for c in np.arange(S['t'][0],S['t'][-1],.1) if min([abs(c-x) for x in cc]+[9])>.35 for m in [maps(S,c)] if m is not None]; V=[u[w] for u in U]; V=np.array(V); md=np.median(V,0); q=((V-md)**2/np.median((V-md)**2,0)).sum(1); ok=q<4*np.median(q); U=np.array(U)[ok]; V=V[ok]
    var=np.median((V-md)**2,0)*2.2; o=np.ones((w.sum(),1))
    h=.05; P=lambda e,n:psf(S['X0'][me]+S['J'][0]@[e,n],S['Y0'][me]+S['J'][1]@[e,n],*S['q'][2:])[w]*S['f']*1e-3
    B=np.stack([P(0,0),(P(1,0)-P(-1,0))/2,(P(0,1)-P(0,-1))/2,o[:,0]],1); W=1/var
    Cv=np.cov(V.T); Iv=np.linalg.inv(.7*Cv+.3*np.diag(np.diag(Cv))+np.eye(len(Cv))*1e-9); H=B.T@Iv@B
    T=[np.stack([P(E[i],NN[i]),o[:,0]],1) for i in np.argsort(sep)[:9]]
    return s,S,[r[w] for r in R],V,B,Iv,H,T
if __name__=='__main__':
    from multiprocessing import Pool
    import pickle
    with Pool(9) as p: R=p.map(sector,D.SEC,chunksize=1)
    pickle.dump(R,open('d/scene.pkl','wb')); rng=np.random.default_rng(1)
    for s,S,r,V,B,Iv,H,T in R: a=np.linalg.solve(len(r)*H,B.T@Iv@sum(r)) if r else [np.nan]*3; print('S%d shift from the archive place x %+.2f y %+.2f pix, blur %.2f x %.2f, slant %.2f, wings %.2f, star %.0f e/s | %d dips: %.1f ppt, lost light E %+.0f N %+.0f | free stars against Gaia (mag)'%(s,*S['q'][:2],*S['q'][2:],S['f'],len(r),a[0],a[1]/a[0],a[2]/a[0]),[round(float(v),2) for v in S['mags'].values()][:5])
    # every sector has its own level of lost background light (it is fitted and taken out sector by sector)
    def red(X,Iv): o=np.ones(len(Iv)); return Iv-np.outer(Iv@o,o@Iv)/(o@Iv@o)
    Q=[red(B,Iv) for *_,B,Iv,H,T in R]
    def total(dr):
        A=sum(len(r)*B[:,:3].T@q@B[:,:3] for (*_,B,Iv,H,T),q,r in zip(R,Q,dr)); v=sum(B[:,:3].T@q@np.sum(r,0) for (*_,B,Iv,H,T),q,r in zip(R,Q,dr) if len(r)); z=np.linalg.solve(A,v); return z[0],z[1]/z[0],z[2]/z[0]
    def qual(dr):
        o=[]
        for k in range(9): A=sum(len(r)*T[k][:,0]@q@T[k][:,0] for (*_,T),q,r in zip(R,Q,dr)); v=sum(T[k][:,0]@q@np.sum(r,0) for (*_,T),q,r in zip(R,Q,dr) if len(r)); o.append((v*v/A*np.sign(v),v/A))
        return o
    real=[r for _,_,r,*_ in R]; print('REAL: depth %.1f ppt of the star, lost light %.1f E %.1f N arcsec'%total(real)); I=np.argsort(sep)[:9]
    for k,(c,d) in enumerate(qual(real)): i=I[k]; print('   on star at E %.0f N %.0f (RP %.1f): chi2 gained %.0f, it would have to fade by %.0f%% of its own light'%(E[i],NN[i],RP[i],c,d*.1/rel[i]))
    o=np.array([total([r if k!=j else [] for k,r in enumerate(real)]) for j in range(len(real))]); print('one sector left out: depth %.1f to %.1f, E %.1f to %.1f, N %.1f to %.1f'%(*np.percentile(o[:,0],[0,100]),*np.percentile(o[:,1],[0,100]),*np.percentile(o[:,2],[0,100])))
    for k in (0,1,2):
        o=[]
        for _ in range(200):
            o.append(total([[V[rng.integers(len(V))]+14.5*T[k][:,0] for _ in r] for _,_,r,V,B,Iv,H,T in R]))
        o=np.array(o); i=I[k]; print('planted 200 times on the star at E %.1f N %.1f: depth %.1f +- %.1f, place E %.1f +- %.1f N %.1f +- %.1f'%(E[i],NN[i],o[:,0].mean(),o[:,0].std(),o[:,1].mean(),o[:,1].std(),o[:,2].mean(),o[:,2].std()))
