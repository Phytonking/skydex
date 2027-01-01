"""Which star dims: picture before/after minus picture in the dip, for sectors 11, 38, 65 and 103; centre of the lost light against the centre of the star's own light, and the best Gaia star for it"""
import csv,glob,numpy as np,lc as L,share as H
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
TT={11:1618.5177,38:2354.7632,65:3090.9957,103:4154.4682}
for s,T in TT.items():
    f=glob.glob(f'd/tc_w_{s}/*.fits')[0]; D=L.load(f); q=(D['q']==0)&np.load(f'd/lc_{s}.npz')['use']; x=D['t']-T; F=D['F']; B0=np.median(F[q][F[q].mean((1,2))<=np.percentile(F[q].mean((1,2)),20)],0); ry,rx=np.mgrid[:15,:15]; rr=np.hypot(rx-D['x0'],ry-D['y0']); mm=np.median(F[q],0); rg=(rr>3)&(rr<6.5); rg&=mm<np.percentile(mm[rg],50); XX=np.c_[np.ones(225),(rx-7).ravel(),(ry-7).ravel()]; cc=np.linalg.lstsq(XX[rg.ravel()],(F-B0)[:,rg].T,rcond=None)[0]; F=F-(XX@cc).T.reshape(-1,15,15); i=q&(np.abs(x)<.14); o=q&(np.abs(x)>.23)&(np.abs(x)<.7); X=np.vander(x[o],3); g=F[o].reshape(o.sum(),-1); co=np.linalg.lstsq(X,g,rcond=None)[0]; d=(np.vander(x[i],3)@co-F[i].reshape(i.sum(),-1)); r=(g-X@co); n=i.sum(); sd=r.std(0)*np.sqrt(1/n+3/o.sum()); d=d.mean(0).reshape(15,15); sd=sd.reshape(15,15)
    yy,xx=H.yy,H.xx; w=np.hypot(xx-D['x0'],yy-D['y0'])<4.5
    X0,Y0=[np.array(v,float) for v in WCS(fits.open(f)[2].header).all_world2pix(H.ra,H.de,0)]
    M=np.median(F[o],0); fit=lambda Z,e:least_squares(lambda p:((p[0]*H.g(p[1],p[2],p[3])+p[4]+p[5]*(xx-7)+p[6]*(yy-7)-Z)/e)[w],[Z[w].max()*4,D['x0'],D['y0'],.7,np.median(Z[w]),0,0],x_scale=[np.abs(Z[w]).max(),.1,.1,.1,10,1,1]); a=fit(d,sd); C=np.linalg.inv(a.jac.T@a.jac); b=fit(M,np.sqrt(np.abs(M))+.02*np.abs(M)); off=np.hypot(a.x[1]-b.x[1],a.x[2]-b.x[2]); c2=2*a.cost/(w.sum()-7); e=np.sqrt((C[1,1]+C[2,2])/2*max(1,c2))
    c=[]
    for j in range(len(H.F)):
        if 0<X0[j]<14 and 0<Y0[j]<14:
            A=np.c_[H.g(X0[j]+b.x[1]-X0[H.me],Y0[j]+b.x[2]-Y0[H.me],b.x[3])[w],np.ones(w.sum()),xx[w]-7,yy[w]-7]/sd[w][:,None]; z=np.linalg.lstsq(A,d[w]/sd[w],rcond=None)[0]; c.append((((d[w]/sd[w]-A@z)**2).sum(),j))
    c.sort(); print('S%d lost light peak S/N %.0f, centre off the star by %.2f +- %.2f pixel (%.1f arcsec)'%(s,(d/sd)[w].max(),off,e,off*21),'| best star:','the target' if c[0][1]==H.me else 'another G %.1f'%H.G[c[0][1]],'next best worse by chi2 %.0f'%(c[1][0]-c[0][0]))
