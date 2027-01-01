"""Part of the light in each aperture that belongs to TIC 13344668 (Gaia DR4 stars drawn with one fitted blur per sector)"""
import csv,glob,re,numpy as np,lc as L
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf
R=[r for r in csv.DictReader(open('stars.csv')) if r['bp_rp'] not in ('','null')]; A=lambda k:np.array([float(r[k]) for r in R]); G,b,ra,de=A('phot_g_mean_mag'),A('bp_rp'),A('ra'),A('dec'); T=G-.00522555*b**3+.0891337*b**2-.633923*b+.0324473; F=10**(-.4*(T-10)); me=[r['source_id'] for r in R].index('2954369296952014976'); yy,xx=np.mgrid[:15,:15]
g=lambda x0,y0,s:(erf((xx+.5-x0)/s/2**.5)-erf((xx-.5-x0)/s/2**.5))*(erf((yy+.5-y0)/s/2**.5)-erf((yy-.5-y0)/s/2**.5))/4
if __name__=='__main__':
    w=csv.writer(open('share.csv','w'),lineterminator='\n'); w.writerow(['sector']+list(L.AP)); print('TESS magnitude %.2f'%T[me])
    for s in (5,32,98,106,107,108,109):
        f=glob.glob(f'd/tc_w_{s}/*.fits')[0]; D=L.load(f); k=D['q']==0; sk=D['F'][:, :2].mean((1,2)); k&=sk<np.percentile(sk[k],40); M=np.median(D['F'][k],0); X,Y=[np.array(v,float) for v in WCS(fits.open(f)[2].header).all_world2pix(ra,de,0)]; r=np.hypot(xx-D['x0'],yy-D['y0']); q=r<5
        psf=lambda p,i:(1-p[2])*g(X[i]+p[3],Y[i]+p[4],p[0])+p[2]*g(X[i]+p[3],Y[i]+p[4],p[1]); mod=lambda p:p[5]*sum(F[i]*psf(p,i) for i in range(len(F))); m0=np.median(M[q]); a=least_squares(lambda p:((mod(p)+p[6]-M)/(np.sqrt(M.clip(0)+50)+.02*M))[q],[.6,1.4,.2,0,0,1000/F[me],m0],bounds=([.3,.7,0,-.6,-.6,0,-1e4],[1.2,4,.8,.6,.6,1e9,1e4]),x_scale=[.6,1.4,.2,.1,.1,1000/F[me],50]); p=a.x; st=p[5]*F[me]*psf(p,me); al=mod(p); ring=(r>3)&(r<6.5); al=al-np.percentile(al[ring],25); o=[st[r<=v].sum()/al[r<=v].sum() for v in L.AP.values()]; w.writerow([s]+['%.4f'%v for v in o]); print('S%d blur %.2f misfit %.1f%% share'%(s,p[0],100*np.abs(mod(p)+p[6]-M)[q].sum()/(M-p[6])[q].sum()),np.round(o,3))
