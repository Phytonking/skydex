"""Which star loses the light? Loss in every pixel during the dips, compared with Kepler's own official star images (PRF files) put at each Gaia star. Dips planted on the neighbours show what those would look like."""
import glob,csv,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
from multiprocessing import Pool
P,T0=15.74540,2455687.085-2454833;BAD=1|2|4|8|16|64|128|256|32768;D=13.4/24
G=[r for r in csv.DictReader(open('d/near.csv')) if float(r['phot_g_mean_mag'])<20.5];RA=293.6736166;DE=42.6665028
ra=np.array([float(r['ra']) for r in G]);de=np.array([float(r['dec']) for r in G]);mag=np.array([float(r['phot_g_mean_mag'] or 99) for r in G]);sep=np.hypot((ra-RA)*np.cos(np.radians(DE)),de-DE)*3600;o=np.argsort(sep);ra,de,mag,sep=ra[o],de[o],mag[o],sep[o]
def prf(mod,out,c,r):
    h=fits.open('d/prf%02d.%d.fits'%(mod,out));A=[];w=[]
    for e in h[1:]:A.append(e.data);w.append(1/(np.hypot(c-e.header['CRVAL1P'],r-e.header['CRVAL2P'])+1))
    w=np.array(w)/sum(w);I=np.tensordot(w,np.array(A),1);return I/I.sum()*2500,h[1].header['CDELT1P']
def img(I,cd,dx,dy):   # share of a star's light in pixels dx,dy away from it
    n=(I.shape[0]-1)/2;return map_coordinates(I,[dy/cd+n,dx/cd+n],order=1,cval=0.)
def loss(t,Y,c,w=1.5*D):
    x=t-c;i=abs(x)<.4*D;o=(abs(x)>.58*D)&(abs(x)<.58*D+w)
    if i.sum()<15 or min((o&(x<0)).sum(),(o&(x>0)).sum())<20:return None
    B=lambda z:np.vander(z,3);p=np.linalg.lstsq(B(x[o]),Y[o],rcond=None)[0];return (B(x[i])@p-Y[i]).mean(0)
def quarter(f):
    h=fits.open(f);a=h[0].header;d=h[1].data;q=a['QUARTER'];t=np.array(d['TIME'],float);Y=np.array(d['FLUX'],float);ok=np.isfinite(t)&((np.array(d['QUALITY'])&BAD)==0);t,Y=t[ok],Y[ok];ap=h[2].data;use=(ap&1)>0;use&=np.isfinite(Y).mean(0)>.95;Y=Y[:,use];k=np.isfinite(Y).all(1);t,Y=t[k],Y[k]
    yy,xx=[z[use]*1. for z in np.mgrid[:ap.shape[0],:ap.shape[1]]];w=WCS(h[2].header);s=w.wcs_world2pix(np.c_[ra,de],0);I,cd=prf(a['MODULE'],a['OUTPUT'],h[2].header['CRVAL1P']+2,h[2].header['CRVAL2P']+2);im=np.median(Y,0);fl=10**(-.4*(mag-mag[0]))
    def M(p):return np.array([img(I,cd,xx-x-p[0],yy-y-p[1]) for x,y in s]).T
    g=int(np.argmin(np.where(sep>5,mag,99)))
    def A(p):S=M(p);rest=[j for j in range(len(s)) if j not in(0,g)];return S,np.c_[S[:,0]+S[:,rest]@fl[rest],S[:,g],np.ones(len(xx))]
    W=1/np.sqrt(im.clip(50)+(.03*im.max())**2)
    def rs(p):a_=A(p)[1];return (a_@np.linalg.lstsq(a_*W[:,None],im*W,rcond=None)[0]-im)*W
    b=min((least_squares(rs,[x,y],diff_step=.02) for x in(-.3,.1,.4) for y in(-.3,.1,.4)),key=lambda r:r.cost);S,a_=A(b.x);c=np.linalg.lstsq(a_*W[:,None],im*W,rcond=None)[0]
    C=T0+P*np.arange(-60,60);L=[v for v in (loss(t,Y,x) for x in C) if v is not None];r=np.random.default_rng(q);N=[]
    while len(N)<300:
        x=r.uniform(t[0]+1,t[-1]-1);ph=(x-T0+P/2)%P-P/2
        if abs(ph)>1.2:
            v=loss(t,Y,x)
            if v is not None:N.append(v)
    N=np.array(N);n=len(L);Cv=np.cov(N.T);Cv=.85*Cv+.15*np.diag(np.diag(Cv))+np.eye(len(Cv))*1e-4*np.trace(Cv)/len(Cv)
    E=1/3600/np.cos(np.radians(DE));J=w.wcs_world2pix(np.array([[RA+E,DE],[RA,DE+1/3600]]),0)-w.wcs_world2pix(np.array([[RA,DE]]),0)
    def at(e,n_):return img(I,cd,xx-s[0,0]-b.x[0]-e*J[0,0]-n_*J[1,0],yy-s[0,1]-b.x[1]-e*J[0,1]-n_*J[1,1])
    gr=np.arange(-14,14.1,1.);fg=np.arange(-2,2.01,.1);H=np.array([[at(e,n_) for n_ in fg] for e in fg]);F=np.array([[at(e,n_) for n_ in gr] for e in gr])
    return dict(q=q,n=n,S=S,L=np.mean(L,0),Ci=np.linalg.inv(Cv)*n,N=N,F=F,H=H,c=c,shift=b.x,mis=abs(a_@c-im).sum()/im.sum(),g=g)
if __name__=='__main__':
    fs=sorted(glob.glob('d/*targ.fits.gz'))
    with Pool(9) as p:R=[r for r in p.map(quarter,fs,chunksize=1) if r['n']]
    for r in R:print('Q%d dips %d, target %.0f e/s, giant %.0f e/s, misfit of the picture %.1f%%, shift %.2f %.2f pixel'%(r['q'],r['n'],r['c'][0],r['c'][1],100*r['mis'],*r['shift']))
    g=R[0]['g'];tl=np.average([r['c'][0] for r in R],weights=[r['n'] for r in R]);gl=np.average([r['c'][1] for r in R],weights=[r['n'] for r in R]);gr=np.arange(-14,14.1,1.)
    def score(Ls):
        num=sum(r['S'].T@r['Ci']@L for r,L in zip(R,Ls));den=sum(np.einsum('ij,ik,kj->j',r['S'],r['Ci'],r['S']) for r in R);chi=np.where(num>0,num,0)**2/np.maximum(den,1e-12)
        fn=sum(r['F']@(r['Ci']@L) for r,L in zip(R,Ls));fd=sum(np.einsum('abi,ij,abj->ab',r['F'],r['Ci'],r['F']) for r in R);f=np.where(fn>0,fn,0)**2/fd;i=np.unravel_index(f.argmax(),f.shape);return num/den,den**-.5,chi,(gr[i[0]],gr[i[1]]),f.max()
    with np.errstate(all='ignore'):a,e,chi,best,fm=score([r['L'] for r in R])
    fg=np.arange(-2,2.01,.1)
    def fine(Ls):
        fn=sum(r['H']@(r['Ci']@L) for r,L in zip(R,Ls));fd=sum(np.einsum('abi,ij,abj->ab',r['H'],r['Ci'],r['H']) for r in R);f=fn**2/fd;i=np.unravel_index(f.argmax(),f.shape);return fg[i[0]],fg[i[1]]
    b0=fine([r['L'] for r in R]);rn=np.random.default_rng(8);pos=np.array([fine([r['N'][rn.integers(0,300,r['n'])].mean(0)-r['N'].mean(0)+a[0]*r['S'][:,0] for r in R]) for _ in range(300)]);print('\nfine place of the lost light: east %+.1f north %+.1f arcsec; dips planted on the star scatter by %.2f and %.2f (middle %+.2f %+.2f)'%(*b0,*pos.std(0),*pos.mean(0)))
    ALL=R
    for nm,q in [('the four detector places: place %d'%m,[i for i,r in enumerate(ALL) if (r['q']+2)%4==m]) for m in range(4)]+[('pictures with misfit below 4%',[i for i,r in enumerate(ALL) if r['mis']<.04]),('misfit above 4%',[i for i,r in enumerate(ALL) if r['mis']>=.04]),('first half',list(range(8))),('second half',list(range(8,len(ALL))))]:
        R=[ALL[i] for i in q];p0=fine([r['L'] for r in R]);ps=np.array([fine([r['N'][rn.integers(0,300,r['n'])].mean(0)-r['N'].mean(0)+a[0]*r['S'][:,0] for r in R]) for _ in range(80)]);print('   %-38s quarters %s: east %+.1f north %+.1f, scatter %.2f %.2f'%(nm,[r['q'] for r in R],*p0,*ps.std(0)))
    R=ALL
    print('\nreal dips: free place east %+.0f north %+.0f arcsec, better than on the target by %.1f'%(*best,fm-chi[0]))
    for j in [x for x in np.argsort(-chi) if mag[x]<20 and sep[x]<20][:6]:print('   star at %.1f arcsec, G %.1f: would lose %.1f +- %.1f e/s (%.3f%% of its light), chi2 worse than the target by %.1f'%(sep[j],mag[j],a[j],e[j],100*a[j]/(tl*10**(-.4*(mag[j]-mag[0]))),chi[0]-chi[j]))
    print('target light %.0f e/s, giant %.0f e/s; loss of the target %.0f ppm'%(tl,gl,1e6*a[0]/tl))
    T=np.zeros((2,2));z=np.zeros(2)
    for r in R:s=r['S'][:,[0,g]];T+=s.T@r['Ci']@s;z+=s.T@r['Ci']@r['L']
    C=np.linalg.inv(T);x=C@z;print('both bright stars free: target %.1f +- %.1f, giant %.1f +- %.1f e/s'%(x[0],C[0,0]**.5,x[1],C[1,1]**.5))
    rng=np.random.default_rng(5);f1=[j for j in range(len(sep)) if 1<sep[j]<3][0];ap=[10.]
    for nm,j in(('target',0),('faint star at 1.9 arcsec',f1),('bright giant',g)):
        # plant a dip that takes as much light from the target's own pixels as the real one
        k=sum(r['S'][:,0]@r['S'][:,0] for r in R)/sum(r['S'][:,0]@r['S'][:,j] for r in R);k=min(k,40);o=[]
        for _ in range(200):
            Ls=[r['N'][rng.integers(0,300,r['n'])].mean(0)-r['N'].mean(0)+a[0]*k*r['S'][:,j] for r in R];_,_,ch,b,_=score(Ls);o.append((*b,ch[0]-ch[f1],ch[0]-ch[g]))
        o=np.array(o);print('planted on the %s (%.0f e/s): free place east %+.1f +- %.1f north %+.1f +- %.1f; target better than faint star by %.0f (%.0f to %.0f), than giant by %.0f (%.0f to %.0f)'%(nm,a[0]*k,o[:,0].mean(),o[:,0].std(),o[:,1].mean(),o[:,1].std(),*np.percentile(o[:,2],[50,2.5,97.5]),*np.percentile(o[:,3],[50,2.5,97.5])))
