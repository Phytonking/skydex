"""How much of the light in each aperture belongs to the star: the stars of Gaia DR4 (TESS light from their colours) are drawn with one fitted blur per sector; the neighbour's brightness is also left free"""
import csv,glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf
import lc as L
R=[r for r in csv.DictReader(open(f'stars.csv')) if r['bp_rp'] not in ('','null')]; G=np.array([float(r['phot_g_mean_mag']) for r in R]); b=np.array([float(r['bp_rp']) for r in R]); T=G-.00522555*b**3+.0891337*b**2-.633923*b+.0324473; F=10**(-.4*(T-10)); ra=np.array([float(r['ra']) for r in R]); de=np.array([float(r['dec']) for r in R]); me=[r['source_id'] for r in R].index(L.Q['gid']); qq=np.hypot((ra-L.RA)*np.cos(np.radians(L.DE)),de-L.DE)*3600; nb,co=np.argsort(qq+1e4*(T>T[me]+6.))[1:3]; print('two nearest stars within 6 magnitudes: %.1f and %.1f arcsec'%(qq[nb],qq[co]))
yy,xx=np.mgrid[:11,:11]; print('TESS magnitudes: star %.3f, neighbour %.3f, third star %.3f; neighbour/star %.4f, third/star %.4f'%(T[me],T[nb],T[co],F[nb]/F[me],F[co]/F[me]))
def g(x0,y0,s): e=lambda u,c:.5*(erf((u+.5-c)/s/2**.5)-erf((u-.5-c)/s/2**.5)); return e(xx,x0)*e(yy,y0)
def psf(x0,y0,p): return (1-p[2])*g(x0,y0,p[0])+p[2]*g(x0,y0,p[1])
rows=[]
for f in sorted([x for x in glob.glob(f'd/tc_{L.ST_}_*/*.fits') if 'tc_2526_12/' not in x],key=lambda x:int(re.search(r'tc_\d+_(\d+)',x)[1])):
    s,t,o,bg,C,rr,dt=L.load(f)
    if len(t)<50 or np.median(o['small'])<500: continue
    M=np.median(C,0); X,Y=WCS(fits.open(f)[2].header).all_world2pix(ra,de,0); w=rr<4.5
    def model(p,nf=None):
        FF=F.copy(); 
        if nf is not None: FF[nb]=nf*F[me]
        return p[5]*sum(FF[i]*psf(X[i]+p[3],Y[i]+p[4],p) for i in range(len(FF)))+p[6]
    sg=np.sqrt(M.clip(0)+50)+.02*M.clip(0); x0=[.6,1.4,.2,0,0,M.sum()/F.sum(),0]; lo=[.3,.7,0,-.6,-.6,0,-300]; hi=[1.2,4,.8,.6,.6,1e9,300]
    a=least_squares(lambda p:((model(p)-M)/sg)[w],x0,bounds=(lo,hi),x_scale=np.abs(x0)+.1); c=least_squares(lambda p:((model(p,p[7])-M)/sg)[w],np.r_[a.x,.158],bounds=(lo+[0],hi+[1]),x_scale=np.r_[np.abs(x0)+.1,.1]); p=a.x; me_=p[5]*F[me]*psf(X[me]+p[3],Y[me]+p[4],p); al=model(p)-p[6]; nn=p[5]*F[nb]*psf(X[nb]+p[3],Y[nb]+p[4],p); rc=p[5]*F[co]*psf(X[co]+p[3],Y[co]+p[4],p)
    row=[s]+[me_[rr<=q].sum()/al[rr<=q].sum() for q in L.AP.values()]; rows.append(row); print('sector',s,'blur %.2f'%p[0],'model misfit %.1f%%'%(100*np.abs(model(p)-M)[w].sum()/M[w].sum()),'| share of the star in %s: %s'%('/'.join(L.AP),' '.join('%.3f'%x for x in row[1:])),'| neighbour %.3f third %.3f in small'%(nn[rr<=1.6].sum()/al[rr<=1.6].sum(),rc[rr<=1.6].sum()/al[rr<=1.6].sum()),'| neighbour/star left free: %.3f'%c.x[7])
w=csv.writer(open(f'share{L.ST_}.csv','w'),lineterminator='\n'); w.writerow(['sector']+list(L.AP)); [w.writerow([r[0]]+['%.4f'%x for x in r[1:]]) for r in rows]
