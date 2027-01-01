"""Own count of the lost light in TESS pictures: one blur per sector drawn through all Gaia stars, then the lost light is split between the target and its neighbour. Lost light in units of the target's light"""
import csv,glob,re,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf
from multiprocessing import Pool
from clock import corr
from gaia import S,trap
PAIR={'a':('target','west'),'b':('target','northeast')}; n=13; yy,xx=np.mgrid[:n,:n]
g=lambda x0,y0,s:(erf((xx+.5-x0)/s/2**.5)-erf((xx-.5-x0)/s/2**.5))*(erf((yy+.5-y0)/s/2**.5)-erf((yy-.5-y0)/s/2**.5))/4
def stars(k):
    R=[r for r in csv.DictReader(open(f'd/field_{k}.csv')) if r['bp_rp'] not in ('','null','NaN')]; A=lambda q:np.array([float(r[q]) for r in R]); G,b=A('phot_g_mean_mag'),A('bp_rp'); T=G-.00522555*b**3+.0891337*b**2-.633923*b+.0324473; return [r['source_id'] for r in R],A('ra'),A('dec'),10**(-.4*(T-10))
def sector(a):
    k,f=a; c=S[k]; h=fits.open(f); d=h[1].data; s=int(re.search(r'tc_%s_(\d+)'%k,f)[1]); ids,ra,de,Fl=stars(k); me=ids.index(c['star'][PAIR[k][0]]); nb=ids.index(c['star'][PAIR[k][1]])
    t=np.array(d['TIME'],float); tc=np.array(d['TIMECORR'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); o=np.isfinite(t)&np.isfinite(F).all((1,2))&(q==0); t,tc,F=t[o],tc[o],F[o]; t=t-tc+corr(t-tc+2457000,ra[me],de[me]); ex=np.median(np.diff(t))
    if F.mean()<=0: return None
    X,Y=[np.array(v,float) for v in WCS(h[2].header).all_world2pix(ra,de,0)]; r=np.hypot(xx-X[me],yy-Y[me]); lev=F.mean((1,2)); lo=lev<np.percentile(lev,40); M=np.median(F[lo],0); w=r<5
    psf=lambda p,x,y:(1-p[2])*g(x+p[3],y+p[4],p[0])+p[2]*g(x+p[3],y+p[4],p[1]); mod=lambda p:p[5]*sum(Fl[i]*psf(p,X[i],Y[i]) for i in range(len(Fl)) if -2<X[i]<n+1 and -2<Y[i]<n+1)
    u=M[w].max()/Fl[me]*3; A=least_squares(lambda p:((mod(p)+p[6]-M)/(np.sqrt(M.clip(0)+50)+.02*np.abs(M)))[w],[.6,1.4,.2,0,0,u,np.percentile(M,10)],bounds=([.3,.7,0,-.8,-.8,0,-1e5],[1.2,4,.8,.8,.8,np.inf,1e5]),x_scale=[.6,1.4,.2,.1,.1,u,50]); p=A.x; mis=np.abs(mod(p)+p[6]-M)[w].sum()/(M-p[6])[w].sum()
    L0=p[5]*Fl[me]; B=np.c_[psf(p,X[me],Y[me]).ravel(),psf(p,X[nb],Y[nb]).ravel()]; W=r.ravel()<3.6
    PL=np.c_[np.ones(n*n),(xx-6).ravel(),(yy-6).ravel()]
    def maps(T):
        out=[]
        for j in np.arange(np.ceil((t[0]-T)/c['P']),np.floor((t[-1]-T)/c['P'])+1):
            x=t-T-j*c['P']; z=np.abs(x)<c['dur']*1.9; nin=(np.abs(x)<c['dur']*.3).sum(); a=((x<-c['dur']/2)&z).sum(); b=((x>c['dur']/2)&z).sum(); need=.5*c['dur']/ex
            if nin<.6*.6*c['dur']/ex or a<need or b<need: continue
            m=np.mean([trap(t[z]+v*ex,c['P'],T,c['dur'],c['ing']) for v in (-.33,0,.33)],0); D=np.c_[np.vander(x[z]/c['dur'],3),-m]; co=np.linalg.lstsq(D,F[z].reshape(z.sum(),-1),rcond=None)[0]; out.append(co[3])
        return np.array(out)
    sg=np.sqrt(np.abs(M).ravel()+100)
    def split(D):
        Z=np.c_[B,PL][W]/sg[W][:,None]; q=np.linalg.lstsq(Z,D[W]/sg[W],rcond=None)[0]; tot=[np.linalg.lstsq(np.c_[B[:,i],PL][W]/sg[W][:,None],D[W]/sg[W],rcond=None)[0][0] for i in (0,1)]; sc=[(((D-np.c_[B[:,i],PL]@np.linalg.lstsq(np.c_[B[:,i],PL][W]/sg[W][:,None],D[W]/sg[W],rcond=None)[0])/sg)[W]**2).sum() for i in (0,1)]; return np.r_[q[:2],tot]/L0*100,sc
    E=maps(c['T']); 
    if len(E)==0: return None
    V=np.array([split(e)[0] for e in E]); m,sc=split(E.mean(0)); sec=maps(c['T']+c['P']/2); ms=split(sec.mean(0))[0] if len(sec) else np.full(4,np.nan)
    nul=[]
    for ph in np.r_[np.arange(.16,.36,.04),np.arange(.64,.86,.04)]:
        N=maps(c['T']+ph*c['P']); 
        if len(N): nul.append(split(N.mean(0))[0])
    nul=np.array(nul); return dict(s=s,n=len(E),m=m,each=V,sec=ms,ns=len(sec),null=nul,sc=sc,mis=mis,ratio=Fl[nb]/Fl[me],ex=ex*86400,t=(t[0],t[-1]))
if __name__=='__main__':
    for k in 'ab':
        J=[(k,f) for f in sorted(glob.glob(f'd/tc_{k}_*/*.fits'),key=lambda f:int(re.search(r'tc_._(\d+)',f)[1]))]
        with Pool(9) as p: R=[r for r in p.map(sector,J,chunksize=1) if r]
        gd=dict(a=.0932,b=.179)[k]; ra_=R[0]['ratio']; print('field',k,PAIR[k],'light of the neighbour / target in the TESS band %.4f; Gaia depth says %.3f %% of the target\'s light must go missing'%(ra_,100*gd*ra_))
        for r in R: sd=r['null'].std(0)*1.1; print('S%-3d %2d eclipses, misfit %.1f%%: lost by target %6.3f +- %.3f, by neighbour %6.3f +- %.3f | all on neighbour %.3f +- %.3f | half an orbit later %6.3f (%d) | neighbour fits better than target: %s'%(r['s'],r['n'],100*r['mis'],r['m'][0],sd[0],r['m'][1],sd[1],r['m'][3],sd[3],r['sec'][3],r['ns'],r['sc'][1]<r['sc'][0]))
        sd=np.array([r['null'].std(0)*1.1 for r in R]); M=np.array([r['m'] for r in R]); 
        for i,nm in ((0,'target'),(1,'neighbour'),(3,'total, all on neighbour')):
            s2=np.maximum(sd[:,i],np.median(sd[:,i])*.5); w=1/s2**2; mu=(w*M[:,i]).sum()/w.sum(); chi=(w*(M[:,i]-mu)**2).sum(); e=np.sqrt(1/w.sum()*max(1,chi/(len(w)-1))); print('  mean: %-24s %.3f +- %.3f  (chi2 %.1f / %d; plain scatter of sectors %.3f)'%(nm,mu,e,chi,len(w)-1,M[:,i].std(ddof=1)/np.sqrt(len(w))))
        z=np.array([r['sec'][3] for r in R]); o=np.isfinite(z); w=1/sd[o,3]**2; print('  half an orbit later %.3f +- %.3f'%((w*z[o]).sum()/w.sum(),w.sum()**-.5)); np.save(f'd/res_{k}.npy',np.c_[[r['s'] for r in R],M,sd])
