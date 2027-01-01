import glob,csv,json,os,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; from scipy.optimize import curve_fit,least_squares; from scipy import ndimage as nd; from scipy.spatial import cKDTree
S=(176.4798953526396,-64.84433299466467); c=np.cos(np.radians(S[1])); f=lambda g,k:float(g[k])
G=[g for g in csv.DictReader(open('lawd/gaia.csv')) if g['pmra'] and float(g['ruwe'] or 9)<1.4 and float(g['pmra_error'])<.4 and 15.5<f(g,'phot_g_mean_mag')<20.5]
def moff(p,x0,y0,A,a,b,B): return (B+A*(1+((p[0]-x0)**2+(p[1]-y0)**2)/a**2)**-b)
def fit1(im,x,y,h=4):
    x0,y0=int(round(x)),int(round(y)); 
    if min(x0,y0)<h+2 or y0>=im.shape[0]-h-2 or x0>=im.shape[1]-h-2: return None
    q=im[y0-h:y0+h+1,x0-h:x0+h+1]
    if not np.isfinite(q).all(): return None
    yy,xx=np.mgrid[y0-h:y0+h+1,x0-h:x0+h+1]; b=np.median(q)
    try: p,_=curve_fit(lambda P,*a:moff(P,*a).ravel(),(xx,yy),q.ravel(),p0=(x,y,q.max()-b,1.8,2.5,b),maxfev=600)
    except Exception: return None
    return p if abs(p[0]-x)<2.5 and abs(p[1]-y)<2.5 and p[2]>0 and .7<abs(p[3])<6 else None
out=[]
for fn in sorted(glob.glob('lawd/fits/*.fits')):
    H=fits.open(fn); im=np.nan_to_num(H[1].data.astype(float)); w=WCS(H[1].header); h0=H[0].header; t=Time((h0['EXPSTART']+h0['EXPEND'])/2,format='mjd').jyear; tag=fn.split('hst_')[1][:8]
    im-=nd.median_filter(im[::1,::1],size=25) if im.size<4e6 else nd.zoom(nd.median_filter(im[::4,::4],9),(im.shape[0]/len(im[::4]),im.shape[1]/im[:,::4].shape[1]),order=1)[:im.shape[0],:im.shape[1]]
    sm=nd.gaussian_filter(im,1.0); sig=1.48*np.median(abs(sm[sm!=0])); pk=(sm==nd.maximum_filter(sm,7))&(sm>12*sig); Y,X=np.nonzero(pk); K=cKDTree(np.c_[X,Y])
    dt=t-2017.5; ra=np.array([f(g,'ra')+f(g,'pmra')*dt/3.6e6/c for g in G]); de=np.array([f(g,'dec')+f(g,'pmdec')*dt/3.6e6 for g in G]); P=np.array(w.all_world2pix(ra,de,0)).T
    # bulk offset by voting
    V=np.concatenate([np.c_[X,Y][K.query_ball_point(p,60)]-p for p in P if K.query_ball_point(p,60)]); T=cKDTree(V); n=np.array([len(q) for q in T.query_ball_point(V,1.5)]); o=V[T.query_ball_point(V[n.argmax()],1.5)].mean(0)
    M=[]
    for p,a,d in zip(P,ra,de):
        j=K.query_ball_point(p+o,2.5)
        if len(j)==1:
            m=fit1(im,X[j[0]],Y[j[0]])
            if m is not None: M.append(((a-S[0])*c*3.6e6,(d-S[1])*3.6e6,m[0],m[1],abs(m[3]),m[4]))
    if len(M)<15: print(tag,f'{t:.3f} only',len(M),'matches, offset',o,'votes',n.max(),'peaks',len(X)); continue
    M=np.array(M); k=np.ones(len(M),bool); x0,y0=np.array(w.all_world2pix(*S,0))+o; u,v=(M[:,2]-x0)/1000,(M[:,3]-y0)/1000
    wgt=np.exp(-.5*((u**2+v**2)/1.0**2)); A=np.c_[np.ones(len(M)),u,v]
    for _ in range(12):
        cx=np.linalg.lstsq(A[k],M[k,0],rcond=None)[0]; cy=np.linalg.lstsq(A[k],M[k,1],rcond=None)[0]; r=np.hypot(M[:,0]-A@cx,M[:,1]-A@cy); k=r<max(2.8*np.median(r[k]),2)
    rms=np.sqrt((r[k]**2).mean()/2); a_,b_=np.median(M[k,4]),np.median(M[k,5])
    # two-star fit with the field star shape
    xi,yi=int(round(x0)),int(round(y0)); h=14
    if xi<h or yi<h or yi>=im.shape[0]-h or xi>=im.shape[1]-h: print(tag,f'{t:.3f} off image'); continue
    q=im[yi-h:yi+h+1,xi-h:xi+h+1]; yy,xx=np.mgrid[yi-h:yi+h+1,xi-h:xi+h+1]
    if (q==0).mean()>.05: print(tag,f'{t:.3f} on edge'); continue
    zz=nd.gaussian_filter(q,.8); pk=[(zz[j,i],i+xi-h,j+yi-h) for j,i in zip(*np.nonzero((zz==nd.maximum_filter(zz,5))))]; pk=sorted(pk)[::-1][:2]
    fun=lambda p:(moff((xx,yy),p[0],p[1],p[2],a_,b_,0)+moff((xx,yy),p[3],p[4],p[5],a_,b_,0)+p[6]-q).ravel()
    s=least_squares(fun,[pk[0][1],pk[0][2],pk[0][0],pk[1][1],pk[1][2],pk[1][0],0]); e=np.sqrt(np.diag(np.linalg.inv(s.jac.T@s.jac))*(s.fun**2).mean())
    pos=[]
    for j in(0,3):
        z=np.array([1,(s.x[j]-x0)/1000,(s.x[j+1]-y0)/1000]); pos.append((z@cx,z@cy,e[j]*40,s.x[j+2]))
    pos.sort(key=lambda p:-p[3]); out.append(dict(t=t,A=pos[0],B=pos[1],rms=rms,n=int(k.sum())))
    print(tag,f"{t:.3f} off=({o[0]:.1f},{o[1]:.1f}) refs {k.sum()}/{len(M)} rms {rms:.2f} | A E{pos[0][0]:+.1f} N{pos[0][1]:+.1f} ±{pos[0][2]:.1f} f{pos[0][3]:.3f} | B E{pos[1][0]:+.1f} N{pos[1][1]:+.1f} ±{pos[1][2]:.1f} f{pos[1][3]:.3f} | sep {np.hypot(pos[0][0]-pos[1][0],pos[0][1]-pos[1][1]):.0f} mas",flush=True)
json.dump(out,open('lawd/hst.json','w'))
