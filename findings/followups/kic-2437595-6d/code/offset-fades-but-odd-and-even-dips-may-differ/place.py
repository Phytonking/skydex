"""Where is the light lost? Kepler strips, official Kepler star images (PRF files), all Gaia stars modelled. Dips planted on the target and on the cluster member at 2.5 arcsec show what each would look like.
usage: place.py [blur pixels] [radius] [half length of dip, d]"""
import glob,csv,sys,os,numpy as np;from astropy.io import fits;from astropy.wcs import WCS;from scipy.ndimage import map_coordinates,gaussian_filter;from scipy.optimize import least_squares;from multiprocessing import Pool
P,T0=5.711635,902.520;RA,DE=290.236554,37.768381;BAD=1|2|4|8|16|64|256|32768
G=[r for r in csv.DictReader(open('d/gaia.csv')) if r['phot_g_mean_mag'] and float(r['phot_g_mean_mag'])<20.8]
ra=np.array([float(r['ra']) for r in G]);de=np.array([float(r['dec']) for r in G]);mag=np.array([float(r['phot_g_mean_mag']) for r in G]);sep=np.hypot((ra-RA)*np.cos(np.radians(DE)),de-DE)*3600;k=np.argsort(sep);k=k[sep[k]<75];ra,de,mag,sep=ra[k],de[k],mag[k],sep[k]
fg=np.arange(-3,3.01,.1)
def prf(mod,out,c,r,blur):
    h=fits.open('d/prf%02d.%d.fits'%(mod,out));A=[];w=[]
    for e in h[1:]:A.append(e.data);w.append(1/(np.hypot(c-e.header['CRVAL1P'],r-e.header['CRVAL2P'])+1))
    w=np.array(w)/sum(w);I=np.tensordot(w,np.array(A),1);I=I/I.sum()*2500;cd=h[1].header['CDELT1P'];return (gaussian_filter(I,blur/cd) if blur else I),cd
def img(I,cd,dx,dy):n=(I.shape[0]-1)/2;return map_coordinates(I,[dy/cd+n,dx/cd+n],order=1,cval=0.)
def quarter(a):
    D,blur,Rpx,HD=a;Z=[np.load(f) for s in('100000941','100000931') for f in[f'd/k/{s}_{D}.npz'] if os.path.exists(f)];q=int(Z[0]['quarter']);c0=min(z['col'][0] for z in Z);r0=min(z['row'][0] for z in Z);nx=max(z['col'][-1] for z in Z)-c0+1;ny=max(z['row'][-1] for z in Z)-r0+1;M=np.full((len(Z[0]['t']),ny,nx),np.nan,np.float32)
    for z in Z:M[:,z['row'][0]-r0:z['row'][-1]-r0+1,z['col'][0]-c0:z['col'][-1]-c0+1]=z['F']
    t=Z[0]['t'];ok=np.isfinite(t)&((Z[0]['q']&BAD)==0);gd=np.isfinite(M[ok]).mean(0)>.9;ok&=np.isfinite(M[:,gd]).all(1);t=t[ok];M=M[ok];yy,xx=np.mgrid[:ny,:nx]
    w=WCS(fits.Header.fromstring(str(Z[0]['wcs'])));s=w.all_world2pix(np.c_[ra,de],0);s=s+[Z[0]['c0']-c0,Z[0]['r0']-r0];I,cd=prf(int(Z[0]['mod']),int(Z[0]['out']),c0+s[0,0],r0+s[0,1],blur)
    X,Y=xx[gd]*1.,yy[gd]*1.;im=np.median(M[:,gd],0).astype(float);use=[j for j in range(len(s)) if -4<s[j,0]<nx+3 and -4<s[j,1]<ny+3];fl=1.74e5*10**(-.4*(mag[use]-12));W=1/np.sqrt(im.clip(20)+(.03*im.clip(0))**2+25)
    def sol(p):
        A=np.c_[np.array([img(I,cd,X-s[j,0]-p[0],Y-s[j,1]-p[1]) for j in use]).T*fl,np.ones(len(X)),X-X.mean(),Y-Y.mean()];B=np.vstack([A*W[:,None],np.c_[np.eye(len(use))/.3,np.zeros((len(use),3))]]);v=np.r_[im*W,np.ones(len(use))/.3];c=np.linalg.lstsq(B,v,rcond=None)[0];return A,c,B@c-v
    b=min((least_squares(lambda p:sol(p)[2],[x,y],diff_step=.02,x_scale=.1,loss='soft_l1') for x in(-.2,.2) for y in(-.2,.2)),key=lambda r:r.cost).x;A,c,_=sol(b);mis=abs(A@c-im).sum()/im.clip(0).sum()
    v=np.hypot(X-s[0,0]-b[0],Y-s[0,1]-b[1])<Rpx;F=M[:,gd][:,v].astype(float);Xv,Yv=X[v],Y[v]
    def loss(x):
        h=t-x;i=abs(h)<HD;o=(abs(h)>.10)&(abs(h)<.46)
        if i.sum()<3 or min((o&(h<0)).sum(),(o&(h>0)).sum())<6:return None
        p=np.polyfit(h[o],F[o],1);return p[1]+p[0]*h[i].mean()-F[i].mean(0)
    ks=np.arange(np.ceil((t[0]-T0)/P),(t[-1]-T0)/P);LK=[(n,l) for n,l in((n,loss(T0+P*n)) for n in ks) if l is not None];KK=np.array([n for n,_ in LK]);L=[l for _,l in LK];N=[l for x in np.linspace(.56,P-.56,28) for l in(loss(T0+P*n+x) for n in ks) if l is not None];N=np.array(N);L=np.array(L)
    s1=1.48*np.median(abs(N-np.median(N,0)),0);N=N[(abs(N-np.median(N,0))/s1).max(1)<7];kp=(abs(L)/s1).max(1)<9;L=L[kp];KK=KK[kp];rng=np.random.default_rng(q);rng.shuffle(N);n1=len(N)//2
    def inv(N):C=np.cov(N.T);return np.linalg.inv(.85*C+.15*np.diag(np.diag(C))+np.eye(len(C))*1e-4*np.trace(C)/len(C))
    Ci=inv(N)*len(L);Ch=inv(N[:n1])*len(L);E=1/3600/np.cos(np.radians(DE));J=w.all_world2pix(np.array([[RA+E,DE],[RA,DE+1/3600]]),0)-w.all_world2pix(np.array([[RA,DE]]),0)
    S=np.array([img(I,cd,Xv-s[j,0]-b[0],Yv-s[j,1]-b[1]) for j in use[:25]]).T;H=np.array([[img(I,cd,Xv-s[0,0]-b[0]-e*J[0,0]-n*J[1,0],Yv-s[0,1]-b[1]-e*J[0,1]-n*J[1,1]) for n in fg] for e in fg])
    return dict(q=q,k=KK,n=len(L),L=L.mean(0),all=L,Ci=Ci,Ch=Ch,N=N[n1:],S=S,H=H,c=c[:25]*fl[:25],mis=mis,b=b,use=use[:25],cov=float(v.sum()/(np.pi*Rpx**2)))
def chis(R,Ls,K='Ci'):
    num=sum(r['S'].T@(r[K]@L) for r,L in zip(R,Ls));den=sum(np.einsum('ij,ik,kj->j',r['S'],r[K],r['S']) for r in R);return num/den,den**-.5,np.where(num>0,num,0)**2/den
def fine(R,Ls,K='Ci',key='fd'):
    for r in R:
        if key+K not in r:r[key+K]=np.einsum('abi,ij,abj->ab',r['H'],r[K],r['H'],optimize=True);r['HC'+K]=r['H']@r[K]
    fn=sum(r['HC'+K]@L for r,L in zip(R,Ls));fd=sum(r[key+K] for r in R);f=np.where(fn>0,fn,0)**2/fd;i=np.unravel_index(f.argmax(),f.shape);return fg[i[0]],fg[i[1]],f.max()
if __name__=='__main__':
    a=sys.argv[1:];blur=float(a[0]) if a else 0;Rpx=float(a[1]) if len(a)>1 else 4.3;HD=float(a[2]) if len(a)>2 else .065;DD=sorted({f.split('_')[-1][:-4] for f in glob.glob('d/k/*.npz')})
    with Pool(int(os.environ.get("NP","9"))) as p:R=p.map(quarter,[(D,blur,Rpx,HD) for D in DD],chunksize=1)
    same=min(len(r['use']) for r in R);print('star images widened by',blur,'pixel, radius',Rpx,'| quarters',len(R),'dips',sum(r['n'] for r in R))
    # keep stars common to all quarters, by catalogue number
    com=[j for j in R[0]['use'] if all(j in r['use'] for r in R)]
    for r in R:i=[r['use'].index(j) for j in com];r['S']=r['S'][:,i];r['c']=r['c'][i]
    if not a:
        for r in R:print('  Q%d dips %d misfit %.1f%% shift %.2f %.2f target %.0f e/s (Gaia %.0f) member %.0f pixels %.2f'%(r['q'],r['n'],100*r['mis'],*r['b'],r['c'][0],1.74e5*10**(-.4*(mag[0]-12)),r['c'][1],r['cov']))
    Ls=[r['L'] for r in R];A,e,ch=chis(R,Ls);f=fine(R,Ls);tl=np.average([r['c'][0] for r in R],weights=[r['n'] for r in R]);ml=np.average([r['c'][1] for r in R],weights=[r['n'] for r in R]);print('loss on the target %.2f +- %.2f e/s = %.0f ppm; free place east %+.1f north %+.1f, better by %.1f'%(A[0],e[0],1e6*A[0]/tl,*f[:2],f[2]-ch[0]))
    for j in np.argsort(-ch)[:6]:print('   star %.1f arcsec G %.2f loses %.2f +- %.2f e/s, chi2 worse than target by %.1f'%(sep[com[j]],mag[com[j]],A[j],e[j],ch[0]-ch[j]))
    a or np.savetxt('c_real.csv',[f[:2]],fmt='%.1f',delimiter=',',header='east arcsec,north arcsec',comments='')
    rng=np.random.default_rng(4)
    for nm,j in(('target',0),('member',1)):
        k=sum(r['S'][:,0]@r['S'][:,0] for r in R)/sum(r['S'][:,0]@r['S'][:,j] for r in R);o=[]
        for _ in range(400):
            X=[r['N'][rng.integers(0,len(r['N']),r['n'])].mean(0)-r['N'].mean(0)+A[0]*k*r['S'][:,j] for r in R];c_=chis(R,X,'Ch')[2];g=fine(R,X,'Ch');o.append((g[0],g[1],g[2]-c_[0],c_[0]-c_[1]))
        o=np.array(o);a or np.savetxt('c_%s.csv'%nm,o[:,:2],fmt='%.1f',delimiter=',',header='east arcsec,north arcsec',comments='');far=np.hypot(o[:,0]-(o[:,0].mean()),o[:,1]-o[:,1].mean());print('planted on the %s: place east %+.2f +- %.2f north %+.2f +- %.2f; gain of the free place median %.1f, at least as big as seen in %.0f%%; target minus member chi2 %.0f (%.0f to %.0f)'%(nm,o[:,0].mean(),o[:,0].std(),o[:,1].mean(),o[:,1].std(),np.median(o[:,2]),100*(o[:,2]>=f[2]-ch[0]).mean(),*np.percentile(o[:,3],[50,2.5,97.5])))
    bs=np.array([fine([R[i] for i in z],[R[i]['all'][rng.integers(0,len(R[i]['all']),R[i]['n'])].mean(0) for i in z])[:2] for z in(rng.integers(0,len(R),len(R)) for _ in range(300))]);print('quarters and dips drawn again: east %+.2f +- %.2f north %+.2f +- %.2f'%(bs[:,0].mean(),bs[:,0].std(),bs[:,1].mean(),bs[:,1].std()))
    if not a:
        for m in range(4):q=[r for r in R if r['q']%4==m];g=fine(q,[r['L'] for r in q]);c_=chis(q,[r['L'] for r in q]);print('   detector place %d quarters %s: east %+.1f north %+.1f (gain %.1f), target minus member %.0f, loss %.0f ppm'%(m,[r['q'] for r in q],*g[:2],g[2]-c_[2][0],c_[2][0]-c_[2][1],1e6*c_[0][0]/np.mean([r['c'][0] for r in q])))
