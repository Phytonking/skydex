"""positions of A and B in the 2025 Webb MIRI F770W image, tied to Gaia DR4 stars in the same image"""
import csv,json,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares; from scipy import ndimage as nd
S=(176.4798953526396,-64.84433299466467); c=np.cos(np.radians(S[1]))
H=fits.open('jw07564-o004_t002_miri_f770w.fits'); im=np.nan_to_num(H['SCI'].data.astype(float)); w=WCS(H['SCI'].header); t=2000+(H['SCI'].header['MJD-AVG']-51544.5)/365.25
G=[g for g in csv.DictReader(open('gaia.csv')) if g['pmra'] and float(g['ruwe'] or 9)<1.4 and float(g['pmra_error'])<.5]
def psf(p,x,y): return p[2]*(1+((x-p[0])**2+(y-p[1])**2)/p[3]**2)**-abs(p[4])
def fit(x,y,h=5):
    x0,y0=int(round(x)),int(round(y)); q=im[y0-h:y0+h+1,x0-h:x0+h+1]
    if q.shape!=(2*h+1,)*2 or (q==0).any(): return None
    yy,xx=np.mgrid[y0-h:y0+h+1,x0-h:x0+h+1]; b=np.median(q); j,i=np.unravel_index(q.argmax(),q.shape)
    s=least_squares(lambda p:(psf(p,xx,yy)+p[5]-q).ravel(),[x0-h+i,y0-h+j,q.max()-b,2,2.5,b]); p=s.x
    n=1.48*np.median(abs(s.fun)); return (*p,p[2]/n) if np.hypot(p[0]-x,p[1]-y)<3 and p[2]>8*n and 1<abs(p[3])<5 else None
M=[]
for g in G:
    d=t-2017.5; a=float(g['ra'])+float(g['pmra'])*d/3.6e6/c; e=float(g['dec'])+float(g['pmdec'])*d/3.6e6; x,y=map(float,w.all_world2pix(a,e,0))
    if 8<x<im.shape[1]-8 and 8<y<im.shape[0]-8:
        m=fit(x,y)
        if m: M.append(((a-S[0])*c*3.6e6,(e-S[1])*3.6e6,m[0],m[1],abs(m[3]),abs(m[4]),m[6],float(g['phot_g_mean_mag']),x,y))
M=np.array(M); print('Gaia stars measured',len(M)); x0,y0=map(float,w.all_world2pix(*S,0))
def solve(k,M=M,mode='affine'):
    u,v=(M[:,2]-x0)/1e3,(M[:,3]-y0)/1e3; A=np.c_[np.ones(len(M)),u,v]; k=k.copy()
    for _ in range(15):
        cx=np.linalg.lstsq(A[k],M[k,0],rcond=None)[0]; cy=np.linalg.lstsq(A[k],M[k,1],rcond=None)[0]; r=np.hypot(M[:,0]-A@cx,M[:,1]-A@cy); k=k&(r<max(3*np.median(r[k]),8))
    return cx,cy,k,r
o=(np.median(M[:,2]-M[:,8]),np.median(M[:,3]-M[:,9])); print('WCS offset px',o)
fw,be=np.median(M[:,4]),np.median(M[:,5])
xi,yi=int(round(x0)),int(round(y0))
def two(h=6,fw=fw,be=be,sl=True):
    q=im[yi-h:yi+h+1,xi-h:xi+h+1]; yy,xx=np.mgrid[yi-h:yi+h+1,xi-h:xi+h+1]
    f=lambda p:(psf((p[0],p[1],p[2],fw,be),xx,yy)+psf((p[3],p[4],p[5],fw,be),xx,yy)+p[6]+(p[7]*(xx-x0)+p[8]*(yy-y0) if sl else 0)-q).ravel()
    g=lambda E,N:w.all_world2pix(S[0]+E/3600/c,S[1]+N/3600,0); a,b=map(np.ravel,(g(-.24,.04),g(.16,0)))
    s=least_squares(f,[*a,q.max(),*b,q.max()/4,np.median(q),0,0]); e=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac))*(s.fun**2).mean()); return s.x,e
R=[]
for name,cut in (('all',0),('snr>20',20),('snr>40',40)):
    cx,cy,k,r=solve(M[:,6]>cut); rms=np.sqrt((r[k]**2).mean()/2); print(f'{name}: {k.sum()} stars, rms {rms:.1f} mas')
    for h in(5,6,8):
      for sc in(.93,1,1.07):
        p,e=two(h,fw*sc); z=[]
        for j in(0,3):
            v=np.array([1,(p[j]-x0)/1e3,(p[j+1]-y0)/1e3]); z+= [v@cx,v@cy,e[j]*abs(cx[1:]).max()/1e3]
        R.append(z); 
        if sc==1: print('  box',h,'A E%+.1f N%+.1f ±%.1f  B E%+.1f N%+.1f ±%.1f'%tuple(z),'flux ratio %.2f'%(p[5]/p[2]))
R=np.array(R); m=np.median(R,0); print('spread',R.std(0).round(1)); print('median',m.round(1)); cx,cy,k,r=solve(M[:,6]>20)
# how well do faint single stars behave? residuals by snr
for lo,hi in((8,20),(20,50),(50,1e9)): q=(M[:,6]>lo)&(M[:,6]<=hi)&(r<80); print('snr',lo,hi,q.sum(),'rms per axis %.1f'%np.sqrt((r[q]**2).mean()/2))
nr=np.hypot(M[:,0],M[:,1])<20000; print('within 20 arcsec: n',(nr&k).sum(),'mean resid', [(M[nr&k,i]-np.c_[np.ones(len(M)),(M[:,2]-x0)/1e3,(M[:,3]-y0)/1e3][nr&k]@cc).mean().round(1) for i,cc in((0,cx),(1,cy))])
json.dump(dict(t=t,R=R.tolist(),med=m.tolist(),spread=R.std(0).tolist()),open('jw.json','w'))
H_=json.load(open('hst.json')); 
for s,i in(('A',0),('B',3)):
    for ax in(0,1):
        T=np.array([d['t'] for d in H_]); y=np.array([d[s][ax] for d in H_]); q=np.polyfit(T-2020,y,1); print(s,'EN'[ax],'HST-only line at Webb date %.1f, Webb %.1f'%(np.polyval(q,t-2020),m[i+ax]),'-> motion %.1f mas/yr'%((m[i+ax]-y.mean())/(t-T.mean())))
