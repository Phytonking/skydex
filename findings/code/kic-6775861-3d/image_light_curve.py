"""Light of KIC 6775861 from the public Kepler images of its neighbour KIC 6775879, and the place where the light goes missing.
Needs numpy, scipy, astropy, gaia_field.csv, and NASA's image shapes (kplrMM.O_2011265_prf.fits, Kepler focal-plane files at MAST) in the folder prf/.
python3 image_light_curve.py [quarters]   -> image_light_curve_qNN.csv; with more than two quarters also the image test (source_test.txt)"""
import io,gzip,numpy as np,warnings; warnings.simplefilter('ignore')
from astropy.io import fits
from scipy.ndimage import map_coordinates
from scipy.optimize import nnls
import urllib.request, glob, os
PRF='prf/'; X=.0204322; FG=lambda g:2.175e5*10**(-.4*(np.asarray(g,float)-12))      # electrons per second of a star of Gaia magnitude g
BAD=sum(1<<b for b in (0,1,2,3,5,6,8,12,14,15,16))        # attitude tweak, safe mode, coarse pointing, Earth point, desaturation, argabrightening, manual exclusion, detector anomaly, no fine pointing, no data; flags of the bright target itself (cosmic ray, outlier) are kept
def url(k,s): return f'https://stpubdata.s3.amazonaws.com/kepler/public/target_pixel_files/{k//100000:04d}/{k:09d}/kplr{k:09d}-{s}_lpd-targ.fits.gz'
def read(u,box=None):
    b=gzip.decompress(urllib.request.urlopen(u,timeout=300).read()); h=fits.open(io.BytesIO(b),memmap=False); d=h[1].data; a=h[2].data; w=h[2].header
    return dict(t=np.asarray(d['TIME'],float),q=np.asarray(d['QUALITY'],int),C=np.asarray(d['FLUX'],'f4'),bk=np.asarray(d['FLUX_BKG'],'f4'),p=np.c_[d['POS_CORR1'],d['POS_CORR2']].astype('f4'),ap=(np.asarray(a)&1)>0,opt=(np.asarray(a)&2)>0,w=[float(w[x]) for x in ('CRPIX1','CRPIX2','CRVAL1','CRVAL2','CDELT1','CDELT2','PC1_1','PC1_2','PC2_1','PC2_2')],c=int(w['CRVAL1P']),r=int(w['CRVAL2P']),mod=int(h[0].header['MODULE']),out=int(h[0].header['OUTPUT']),kp=h[0].header.get('KEPMAG'),qn=h[0].header.get('QUARTER'))
def sky2pix(w,ra,dec):
    """tangent projection of the file's own sky position -> column, row counted from 0"""
    a,d,a0,d0=np.radians(ra),np.radians(dec),np.radians(w[2]),np.radians(w[3]); z=np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(a-a0); xi=np.degrees(np.cos(d)*np.sin(a-a0)/z); et=np.degrees((np.sin(d)*np.cos(d0)-np.cos(d)*np.sin(d0)*np.cos(a-a0))/z)
    M=np.array([[w[4]*w[6],w[4]*w[7]],[w[5]*w[8],w[5]*w[9]]]); x,y=np.linalg.solve(M,np.stack([np.atleast_1d(xi),np.atleast_1d(et)])); return x+w[0]-1,y+w[1]-1
_H={}
class Prf:
    def __init__(s,mod,out,c,r):
        k=(mod,out)
        if k not in _H:
            h=fits.open(f'{PRF}kplr{mod:02d}.{out}_2011265_prf.fits',memmap=False); _H.clear(); _H[k]=[(x.data.astype(float),x.header['CRVAL1P'],x.header['CRVAL2P'],x.header['CDELT1P'],x.header['CRPIX1P'],x.header['CRPIX2P']) for x in h[1:]]
        W=[1/max(np.hypot(c-x[1],r-x[2]),10.)**1. for x in _H[k]]; s.d=sum(w*x[0] for w,x in zip(W,_H[k]))/sum(W); s.st=_H[k][0][3]; s.d/=s.d.sum()*s.st**2; s.cx,s.cy=_H[k][0][4]-1,_H[k][0][5]-1
    def at(s,dx,dy): return map_coordinates(s.d,[np.ravel(dy)/s.st+s.cy,np.ravel(dx)/s.st+s.cx],order=1,cval=0.).reshape(np.shape(dx))
def good(Z): return np.isfinite(Z['t'])&((Z['q']&BAD)==0)&np.isfinite(Z['C'][:,Z['ap']]).all(1)
def scene(Z,x,y,g,prf,me):
    """x,y,g of all Gaia stars on and around the stamp (me = index of our star). Fits one common shift and the light of every star; returns shift, light of our star / expected, map of the residual"""
    ok=good(Z); im=np.median(Z['C'][ok],0); ap=Z['ap']; yy,xx=np.nonzero(ap); v=im[ap]; s=np.sqrt(np.maximum(v,0)/20+4+(.02*np.maximum(v,0))**2); F=FG(g); best=None
    def fit(dx,dy):
        A=np.stack([prf.at(xx-a-dx,yy-b-dy)*f for a,b,f in zip(x,y,F)]+[np.ones(len(v))*20,-np.ones(len(v))*20],1); reg=np.diag(np.r_[np.where(F>300,.05,3.),0,0]); pr=np.r_[np.where(F>300,.05,3.),0,0]; c,r=nnls(np.r_[A/s[:,None],reg],np.r_[v/s,pr]); return r,c,A@c
    c0=(0.,0.)
    for st in (.4,.2,.1,.05):
        o=[(fit(c0[0]+i*st,c0[1]+j*st)[0],c0[0]+i*st,c0[1]+j*st) for i in (-1,0,1) for j in (-1,0,1)]; b=min(o); c0=b[1:]
    r,c,m=fit(*c0); return c0,float(c[me]),float(np.sqrt(np.mean(((v-m)/s)**2))),c[:len(x)]
def basis(Z,ok,far,half=1.5,npc=6):
    """slow changes (cosines down to `half` days per half wave, separate after every gap > 0.9 d is not needed at this noise), pointing, and the changes of the bright target's own pixels (far from our star)"""
    t=Z['t'][ok]; u=(t-t[0])/np.ptp(t); B=[np.cos(np.pi*u[:,None]*np.arange(int(np.ptp(t)/half)+1))]; C=Z['C'][ok]; p=np.nan_to_num(Z['p'][ok]); p=p-np.median(p,0)
    if np.std(p)>0: B.append(np.c_[p,p**2,p[:,:1]*p[:,1:]])
    D=C[:,far]
    if D.shape[1]>=4:
        D=D/np.sqrt(np.maximum(np.median(D,0),1)+30.); D=D-np.median(D,0); s=1.4826*np.median(abs(D),0)+1e-6; U,W,_=np.linalg.svd(np.clip(D,-8*s,8*s),full_matrices=False); B.append(U[:,:min(npc,D.shape[1]-2)])
    B=np.concatenate(B,1); B/=np.sqrt((B**2).sum(0))+1e-12; q,r=np.linalg.qr(B); return t,q[:,abs(np.diag(r))>1e-6]
def clipfit(Y,q,it=3,k=4.):
    Y0=Y.copy()
    for i in range(it): R=Y0-q@(q.T@Y); e=1.4826*np.median(abs(R),0)+1e-9; Y=np.where(abs(R)>k*e,Y0-R+np.clip(R,-k*e,k*e),Y0)
    return Y0-q@(q.T@Y),e
def extract(Z,sx,sy,g,prf,fake=None,rad=3.2):
    """-> t, light lost or gained (units of the star's light), its error, pixel weights. fake: array of the relative light of the star at every exposure (1 = normal)"""
    ok=good(Z); ap=Z['ap']; yy,xx=np.nonzero(ap); d=np.hypot(xx-sx,yy-sy); P=prf.at(xx-sx,yy-sy); F=float(FG(g)); near=d<rad; far=(d>3.)&(np.median(Z['C'][ok][:,ap],0)>40)
    if near.sum()<3 or P[near].sum()<.25: return None
    C=Z['C'][:,ap]
    if fake is not None: C=C+((fake-1)*F)[:,None].astype('f4')*P.astype('f4')
    fm=np.zeros(ap.shape,bool); fm[yy[far],xx[far]]=True; ZZ=dict(Z); ZZ['C']=np.zeros(Z['C'].shape,'f4'); ZZ['C'][:,ap]=C; t,q=basis(ZZ,ok,fm); Y=C[ok][:,near].astype(float); R,e0=clipfit(Y,q); R=np.clip(R,-5*e0,5*e0); k=len(R)//2; V=np.cov(R[:2*k].reshape(k,2,-1).mean(1).T); V=np.atleast_2d(V); V[np.diag_indices_from(V)]*=1.03; p=P[near]; w=np.linalg.solve(V,p); w/=p@w
    y=(Y@w)/F; r,e=clipfit(y[:,None],q); r=r[:,0]; e=float(e[0]); return dict(t=t,r=r.astype('f4'),e=e,level=float(np.median(y)),share=float(p.sum()),n=int(near.sum()),raw=float(np.std(np.diff(y))/2**.5),ok=ok,w=w,near=(yy[near],xx[near]),basis=q,pix=R.astype('f4'),epix=e0)
T30,RN=1625.35,100.          # exposure (s), read-out noise (electrons)
def sort_scene(Z,q,r,nb,prf):
    yr=2009.4+.2515*(q-1)+.12-2017.5; x,y=sky2pix(Z['w'],nb.ra+np.nan_to_num(nb.pmra)*yr/3.6e6/np.cos(np.radians(nb.dec)),nb.dec+np.nan_to_num(nb.pmdec)*yr/3.6e6); ny,nx=Z['ap'].shape; k=((x>-5)&(x<nx+5)&(y>-5)&(y<ny+5))|(nb.id.values==r.id); return x[k],y[k],nb.g.values[k],int(np.flatnonzero(nb.id.values[k]==r.id)[0]),nb.id.values[k]
def prep(Z,q,r,nb,geo=None,fake=None):
    """one quarter: detrended pixels near the star, best light, its error. geo: result of the scene fit of an earlier call"""
    if geo is None:
        prf=Prf(Z['mod'],Z['out'],Z['c']+Z['x'],Z['r']+Z['y']); x,y,g,me,ids=sort_scene(Z,q,r,nb,prf); sh,lev,rms,fl=scene(Z,x,y,g,prf,me); a=good(Z); im=np.median(Z['C'][a],0); geo=dict(prf=prf,sx=x[me]+sh[0],sy=y[me]+sh[1],sh=sh,lev=lev,rms=rms,im=im,xs=x+sh[0],ys=y+sh[1],gs=g,ids=ids)
    o=extract(Z,geo['sx'],geo['sy'],r.g,geo['prf'],fake=fake)
    if o is None: return None
    yy,xx=o['near']; P=geo['prf'].at(xx-geo['sx'],yy-geo['sy']); F=float(FG(r.g)); var=(np.maximum(geo['im'][yy,xx],0)+Z['bk'])/T30+270*RN**2/T30**2; o['theory']=float(1/np.sqrt((P**2/var).sum())/F); w=Z['w']; CD=np.array([[w[4]*w[6],w[4]*w[7]],[w[5]*w[8],w[5]*w[9]]]); o.update(q=o.pop('basis'),R=o.pop('pix'),e=o['e'],ep=o.pop('epix'),yy=yy,xx=xx,sx=geo['sx'],sy=geo['sy'],prf=geo['prf'],M=np.linalg.inv(CD)/3600.,Q=q,P=P); return o,geo
def shape(t,P,T,dur,x=X):
    u=abs((t-T+P/2)%P-P/2); a,b=min(dur,x),max(dur,x); return np.clip((.5*(a+b)-u)/a,0,1)*(1 if dur>=x else dur/x)
class Place:
    def __init__(s,Q,P,T,dur,F):
        s.Q=[]; s.F=F
        for q in Q:
            w=shape(q['t'],P,T,dur); w=w-q['q']@(q['q'].T@w); n=float(w@w)
            if n<.5: continue
            R=q['R']; e=q['e']; ww=np.where(abs(R)>5*e,0.,1.); a=-(w[:,None]*R*ww).sum(0)/n; s.Q.append((q,a,e/np.sqrt(n)))
    def fit(s,E,N):
        """best common light loss for sources at offsets E,N (arrays, arcsec) -> chi2, loss (units of the star's light)"""
        num=np.zeros(np.shape(E)); den=np.zeros(np.shape(E))
        for q,a,e in s.Q:
            M=q['M']; dx,dy=M[0,0]*E+M[0,1]*N,M[1,0]*E+M[1,1]*N          # arcsec on the sky -> pixels
            for y,x,v,r in zip(q['yy'],q['xx'],a,e): p=q['prf'].at(x-q['sx']-dx,y-q['sy']-dy)*s.F; num+=p*v/r**2; den+=p*p/r**2
        A=np.where(den>0,num/np.maximum(den,1e-30),0); return -np.maximum(num,0)**2/np.maximum(den,1e-30),A
    def best(s,half=14.):
        g=np.arange(-half,half+.1,1.); E,N=np.meshgrid(g,g); c,A=s.fit(E,N); i=np.unravel_index(c.argmin(),c.shape); e0,n0=E[i],N[i]
        for st in (.35,.1):
            g=np.arange(-5,6)*st; E,N=np.meshgrid(e0+g,n0+g); c,A=s.fit(E,N); i=np.unravel_index(c.argmin(),c.shape); e0,n0=E[i],N[i]
        m=float(c.min()); h=np.array([.3,-.3]); cc=s.fit(e0+np.r_[h,0,0],n0+np.r_[0,0,h])[0]-m; se=.3/np.sqrt(max(cc[:2].mean(),1e-6)),.3/np.sqrt(max(cc[2:].mean(),1e-6)); return dict(E=float(e0),N=float(n0),eE=float(se[0]),eN=float(se[1]),S=float(np.sqrt(-m)),A=float(A[i]),chi0=float(s.fit(np.zeros(1),np.zeros(1))[0][0]-m))

STAMPS=['2009131105131','2009166043257','2009259160929','2009350155506','2010078095331','2010174085026','2010265121752','2010355172524','2011073133259','2011177032512','2011271113734','2012004120508','2012088054726','2012179063303','2012277125453','2013011073258','2013098041711','2013131215648']
TARGET,G,P,T0,DUR=6775879,19.3522,3.30039,170.5085,1.1          # the Kepler target whose images hold the star; Gaia G; period, mid-time, length used for the image test
class Row: pass
if __name__=='__main__':
    import sys, csv
    quarters=[int(a) for a in sys.argv[1:]] or list(range(2,18)); F=[r for r in csv.DictReader(open('gaia_field.csv'))]; nb=Row()
    for n in ('ra','dec','pmra','pmdec','g'): setattr(nb,n,np.array([float(r[n]) if r[n] else np.nan for r in F]))
    class V(np.ndarray): values=property(lambda s:np.asarray(s))
    nb.g=nb.g.view(V); nb.id=np.array([int(r['gaia_dr3']) for r in F]).view(V); r=Row(); r.id,r.g=2101762243668623232,G; Q=[]
    for q in quarters:
        Z=read(url(TARGET,STAMPS[q])); x,y=sky2pix(Z['w'],nb.ra[nb.id.values==r.id],nb.dec[nb.id.values==r.id]); yy,xx=np.nonzero(Z['ap']); im=np.median(Z['C'][good(Z)],0); d=np.hypot(xx-x[0],yy-y[0]); keep=d<7; keep[np.argsort(-im[yy,xx])[:40]]=True; ap=np.zeros(Z['ap'].shape,bool); ap[yy[keep],xx[keep]]=True; Z['bk']=float(np.nanmedian(Z['bk'][good(Z)][:,Z['ap']])); Z['ap']=ap; Z['x'],Z['y']=x[0],y[0]
        o=prep(Z,q,r,nb)
        if o is None: print('quarter',q,'gives no light'); continue
        o=o[0]; Q.append(o); print('quarter',q,len(o['t']),'exposures, noise %.4f'%o['e'],flush=True)
        with open('image_light_curve_q%02d.csv'%q,'w',newline='') as f: w=csv.writer(f); w.writerow(['time_bjd_minus_2454833','change','error']); w.writerows([round(float(a),5),round(float(b),5),round(float(o['e']),5)] for a,b in zip(o['t'],o['r']))
    if len(Q)>2:
        pl=Place([dict(t=o['t'],R=o['R'],e=o['ep'],q=o['q'],M=o['M'],yy=o['yy'],xx=o['xx'],sx=o['sx'],sy=o['sy'],prf=o['prf']) for o in Q],P,T0,DUR/24,float(FG(G))); print('place of the lost light, arcsec east and north of the star:',pl.best())
