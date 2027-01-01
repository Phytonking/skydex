"""TESS light from raw cutouts, 30-minute points, 3x3 pixels; trends from far pixels and slow knots with the eclipses left out. Electrons per second. Usage: lc.py b"""
import glob,re,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import warnings; warnings.filterwarnings('ignore')
S={'c':dict(tic='77799457',gid='5884015108670210944',ra=237.507635,de=-56.566157,P=7.69971,A=3077.2158,O=4.6985,h=(.2,.2)),'b':dict(tic='222878893',gid='4307007639821008384',ra=285.360948,de=7.400301,P=33.2779,A=2773.500,O=23.37,h=(.36,.26)),'a':dict(tic='461757698',gid='5998833190887565952',ra=231.794880,de=-47.588349,P=33.0528,A=3080.8785,O=13.86,h=(.22,.6))}
mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def ph(t,c,P): return (t-c+P/2)%P-P/2
def window(q,t,x=1.): return (np.abs(ph(t,q['A'],q['P']))<q['h'][0]*x)|(np.abs(ph(t,q['A']+q['O'],q['P']))<q['h'][1]*x)
def one(n,f,kd=2.):
    q=S[n]; s=int(re.search(r'tc_._(\d+)',f)[1]); h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); Q=np.array(d['QUALITY']); ok=np.isfinite(t)&(Q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); x0,y0=WCS(h[2].header).all_world2pix(q['ra'],q['de'],0); t,F=t[ok],F[ok]
    u,i=np.unique(np.floor(t*(48 if s==12 else 144)).astype(int),return_inverse=True); c=np.bincount(i); ny,nx=F.shape[1:]; C=np.array([np.bincount(i,F[:,r,k]) for r in range(ny) for k in range(nx)]).T/c[:,None]; T=np.bincount(i,t)/c; k=c>=.5*np.median(c); T,C=T[k],C[k]; yy,xx=np.mgrid[:ny,:nx]; ap=((np.abs(xx-round(float(x0)))<=1)&(np.abs(yy-round(float(y0)))<=1)).ravel(); m=np.median(C,0); far=(np.hypot(xx-x0,yy-y0)>3).ravel(); bg=np.median(C[:,far&(m<np.percentile(m[far],40))],1); g=np.abs(bg-np.median(bg)); k=g<1200; T,C,bg=T[k],C[k],bg[k]
    out=C[:,far]-C[:,far].mean(0); out=out[:,out.std(0)>0]; U=np.linalg.svd(out/out.std(0),full_matrices=False)[0][:,:3]; kn=np.arange(T[0],T[-1]+kd,kd); H=np.clip(1-np.abs(T[:,None]-kn[None])/kd,0,None); ok=~window(q,T); Z=np.c_[H[:,H[ok].sum(0)>2],U]; Y=C[:,ap].sum(1); w=ok.astype(float)
    for _ in range(8): b=np.linalg.lstsq(Z*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-Z@b; sd=mad(r[ok]); w=ok/np.sqrt(1+(r/2.5/sd)**2)
    return s,T,r,sd,np.median(Y-9*bg)
if __name__=='__main__':
    for n in sys.argv[1:]:
        q=S[n]; Z=sorted([one(n,f) for f in glob.glob(f'd/tc_{n}_*/*.fits')],key=lambda z:z[0]); np.savez(f'd/lc_{n}.npz',s=np.concatenate([np.full(len(z[1]),z[0]) for z in Z]),t=np.concatenate([z[1] for z in Z]),y=np.concatenate([z[2] for z in Z]),e=np.concatenate([np.full(len(z[1]),z[3]) for z in Z]))
        for s,T,r,sd,Y in Z:
            print(n,'S%d %.1f-%.1f points %d noise %.1f mask light %.0f'%(s,T[0],T[-1],len(T),sd,Y))
            for e,c,h in (('A',q['A'],q['h'][0]),('B',q['A']+q['O'],q['h'][1])):
                x=ph(T,c,q['P']); k=np.abs(x)<h*1.3
                if k.sum()>3: print('   ',e,' '.join('%.1f:%.0f'%v for v in zip(x[k][::2]*24,r[k][::2])))
