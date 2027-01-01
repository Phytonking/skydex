"""Is the shifted picture of sector 65 a real other star? The same picture test with a dip planted on the target itself at other times of each sector"""
import glob,numpy as np,lc as L,share as H
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
TT={38:2354.7632,65:3090.9957,103:4154.4682}
def setup(s,real=0):
    f=glob.glob(f'd/tc_w_{s}/*.fits')[0]; D=L.load(f); q=D['q']==0; F=D['F']; B0=np.median(F[q][F[q].mean((1,2))<=np.percentile(F[q].mean((1,2)),20)],0); yy,xx=H.yy,H.xx; rr=np.hypot(xx-D['x0'],yy-D['y0']); mm=np.median(F[q],0); rg=(rr>3)&(rr<6.5); rg&=mm<np.percentile(mm[rg],50); XX=np.c_[np.ones(225),(xx-7).ravel(),(yy-7).ravel()]; cc=np.linalg.lstsq(XX[rg.ravel()],(F-B0)[:,rg].T,rcond=None)[0]; F=F-(XX@cc).T.reshape(-1,15,15); X0,Y0=[np.array(v,float) for v in WCS(fits.open(f)[2].header).all_world2pix(H.ra,H.de,0)]; w=rr<4.5; M=np.median(F[q],0)
    b=least_squares(lambda p:((p[0]*H.g(p[1],p[2],p[3])+p[4]+p[5]*(xx-7)+p[6]*(yy-7)-M)/(np.sqrt(np.abs(M))+.02*np.abs(M)))[w],[M[w].max()*3,D['x0'],D['y0'],.6,np.median(M[w]),0,0]).x; return D['t'],q&(np.load(f'd/lc_{s}.npz')['use'] if real else True),F,X0,Y0,w,b
def pic(t,q,F,X0,Y0,w,b,T,plant):
    yy,xx=H.yy,H.xx; x=t-T; i=q&(np.abs(x)<.14); o=q&(np.abs(x)>.23)&(np.abs(x)<.7)
    if plant and min((x[o]<0).sum(),(x[o]>0).sum())<.8*.47/np.median(np.diff(t)) or i.sum()<.9*.28/np.median(np.diff(t)): return
    X=np.vander(x[o],3); G=F[o].reshape(o.sum(),-1); co=np.linalg.lstsq(X,G,rcond=None)[0]; d=(np.vander(x[i],3)@co-F[i].reshape(i.sum(),-1)).mean(0).reshape(15,15); sd=((G-X@co).std(0)*np.sqrt(1/i.sum()+3/o.sum())).reshape(15,15)
    if plant: d=d+.0035*b[0]*H.g(b[1],b[2],b[3])
    f=lambda c:H.g(c[1],c[2],b[3]); a=least_squares(lambda p:((p[0]*f(p)+p[3]+p[4]*(xx-7)+p[5]*(yy-7)-d)/sd)[w],[.0035*b[0],b[1],b[2],0,0,0],x_scale=[.0005*b[0],.1,.1,1,1,1]).x; c=[]
    for j in range(len(H.F)):
        if np.hypot(X0[j]-X0[H.me],Y0[j]-Y0[H.me])<4: A=np.c_[H.g(X0[j]+b[1]-X0[H.me],Y0[j]+b[2]-Y0[H.me],b[3])[w],np.ones(w.sum()),xx[w]-7,yy[w]-7]/sd[w][:,None]; z=np.linalg.lstsq(A,d[w]/sd[w],rcond=None)[0]; c.append((((d[w]/sd[w]-A@z)**2).sum() if z[0]>0 else 1e9,j))
    me=[x for x in c if x[1]==H.me][0][0]; return np.hypot(a[1]-b[1],a[2]-b[2]),me-min(c)[0],H.G[min(c)[1]]
def job(s):
    S=setup(s); r=np.random.default_rng(s); real=pic(*setup(s,1),TT[s],0); P=[pic(*S,c,1) for c in r.uniform(S[0][0]+.5,S[0][-1]-.5,80) if abs(c-TT[s])>1]; return s,real,np.array([p for p in P if p])
if __name__=='__main__':
    with Pool(3) as p:
        for s,a,P in p.map(job,TT): print('S%d real dip: %.2f pixel off, target worse than the best star by chi2 %.1f (best: G %.1f) | %d dips planted on the target: middle %.2f pixel off, %d of them at least as far off as the real one; another star fits better in %d, by at least as much in %d'%(s,*a,len(P),np.median(P[:,0]),(P[:,0]>=a[0]).sum(),(P[:,1]>0).sum(),(P[:,1]>=a[1]).sum() if a[1]>0 else 0))
