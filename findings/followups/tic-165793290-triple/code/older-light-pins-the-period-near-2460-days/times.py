"""Own eclipse times: TESS (raw images), ZTF (2018-2025, g r i) and Gaia DR4 light (2014-2020). One eclipse shape per eclipse and telescope band; clock = linear clock below; O-C in minutes"""
import glob,re,csv,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from clock import corr
RA,DE=232.692064,58.949227; T0,P=1713.87823,2.41026586   # entry's linear clock (first and last forecast rows)
fc=list(csv.DictReader(open('entry/forecast.csv'))); a,b=fc[0],fc[-1]; n0,n1=int(a['cycle']),int(b['cycle']); P=(float(b['linear_btjd'])-float(a['linear_btjd']))/(n1-n0); T0=float(a['linear_btjd'])-n0*P
def ecl(x,w,g,ex=0):
    """Mikulasek eclipse shape, depth 1; x days from the middle; ex exposure length in days"""
    h=lambda x:1-(1-np.exp(1-np.cosh(np.clip(x/w,-30,30))))**g
    return h(x) if ex==0 else np.mean([h(x+ex*q) for q in(-.4,-.2,0,.2,.4)],0)
def split(t):
    """nearest eclipse: half-cycle number and days from its clock time"""
    k=np.round((t-T0)/(P/2)).astype(int); return k,t-T0-k*P/2
def tess():
    O=[]
    for f in sorted(glob.glob('d/tc_a_*/*.fits'),key=lambda f:int(re.search(r'tc_a_(\d+)',f)[1])):
        h=fits.open(f); d=h[1].data; s=int(re.search(r'tc_a_(\d+)',f)[1]); t,c,F,q=np.array(d['TIME'],float),np.array(d['TIMECORR'],float),np.array(d['FLUX'],float),np.array(d['QUALITY']); k=np.isfinite(t)&np.isfinite(F).all((1,2))&((q&~2048)==0); t,c,F=t[k],c[k],F[k]; t=t-c+corr(t-c+2457000,RA,DE); x0,y0=[float(v) for v in WCS(h[2].header).all_world2pix(RA,DE,0)]; n=F.shape[1]; yy,xx=np.mgrid[:n,:n]; r=np.hypot(xx-x0,yy-y0); M=np.median(F,0); sk=(r>4)&(M<np.percentile(M[r>4],30)); y=(F-np.median(F[:,sk],1)[:,None,None])[:,r<2.3].sum(1); O.append((s,t,y/np.median(y),np.median(np.diff(t))))
    return O
if __name__=='__main__':
    L=tess(); E=[]
    for s,t,y,ex in L:
        k,x=split(t)
        for n in np.unique(k):
            w=(k==n)&(abs(x)<.28)
            if w.sum()>.75*.56/ex and (abs(x[w])<.06).sum()>.8*.12/ex and x[w].min()<-.2 and x[w].max()>.2: E.append([s,n,t[w],x[w],y[w],ex])
    # shape of both eclipses, shared by all sectors; each eclipse has its own time, depth and straight baseline
    Q={}
    for odd in(0,1):
        S=[e for e in E if e[1]%2==odd]
        def one(e,w,g,full=False):
            def f(q): return ecl(e[3]-q,w,g,e[5])
            b=None
            for q in np.linspace(-.012,.012,13):
                A=np.c_[np.ones(len(e[3])),e[3],e[3]**2,-f(q)]; z=np.linalg.lstsq(A,e[4],rcond=None)[0]; r=((e[4]-A@z)**2).sum()
                if b is None or r<b[0]: b=(r,q,z)
            o=least_squares(lambda p:p[1]+p[2]*e[3]+p[3]*e[3]**2-p[4]*f(p[0]/100)-e[4],[b[1]*100,*b[2]]); r=o.fun; 
            if not full: return r
            C=np.linalg.inv(o.jac.T@o.jac)*(r**2).sum()/(len(r)-5); return o.x[0]/100,C[0,0]**.5/100,o.x[4],C[4,4]**.5,r.std()
        o=least_squares(lambda p:np.concatenate([one(e,np.exp(p[0]),np.exp(p[1])) for e in S[::3]]),[np.log(.03),0.],diff_step=.02); w,g=np.exp(o.x); Q[odd]=(w,g); print('primary' if not odd else 'secondary','%d eclipses, width %.4f d, flatness %.2f'%(len(S),w,g))
        for e in S: e.append(one(e,w,g,True))
    R=[('TESS S%d'%e[0],e[1],T0+e[1]*P/2+e[6][0],e[6][0]*1440,e[6][1]*1440,e[6][2]) for e in E]; d={int(r['halfcycle']):r for r in csv.DictReader(open('entry/events.csv'))}; D=np.array([((r[2]-float(d[r[1]]['t_mid_btjd']))*1440,r[1]%2) for r in R if r[1] in d]); print('%d own TESS eclipses; against the entry: %d shared, mean %.2f, scatter %.2f min (middle 68%%: %.2f)'%(len(R),len(D),D[:,0].mean(),D[:,0].std(),np.diff(np.percentile(D[:,0],[16,84]))[0]/2)); print('depths: %.3f and %.3f'%(np.median([r[5] for r in R if r[1]%2==0]),np.median([r[5] for r in R if r[1]%2])))
    # ground and Gaia light
    X=[]
    for b in 'gri':
        Z=[r for r in csv.DictReader(open(f'd/ztf_{b}.csv')) if int(r['catflags'])&32768==0]; mj=np.array([float(r['mjd'])+float(r['exptime'])/2/86400 for r in Z]); t=mj-56999.5+69.184/86400; t=t+corr(t+2457000,RA,DE); X.append(('ZTF '+b,t,10**(-.4*np.array([float(r['mag']) for r in Z])),np.array([r['oid'] for r in Z])))
    Z=[r for r in csv.DictReader(open('d/gphot.csv')) if r['g_flux'] not in('','null')]; X.append(('Gaia G',np.array([float(r['g_obs_time'])-1802.5 for r in Z]),np.array([float(r['g_flux']) for r in Z]),np.array(['g']*len(Z))))
    import pickle; G=[]
    for n,t,f,oid in X:
        u=sorted(set(oid)); i=np.array([u.index(o) for o in oid]); k,x=split(t); ok=np.ones(len(t),bool); ph=2*np.pi*(t-T0)/P; f=f/np.median(f); B=np.c_[[(i==j)*1. for j in range(len(u))]+[np.cos(ph),np.sin(ph),np.cos(2*ph),np.sin(2*ph)]].T; out=abs(x)>.13
        for _ in range(6): z=np.linalg.lstsq(B[out&ok],f[out&ok],rcond=None)[0]; r=f-B@z; s=1.4826*np.median(abs(r[out&ok])); ok=~(out&(abs(r)>4*s))
        ok&=(r<5*s); G.append((n,t[ok],(f/(B@z))[ok],s,k[ok],x[ok])); print(n,'%d points, %d out of range; scatter outside eclipses %.4f; inside primary %d, secondary %d; years %.1f to %.1f'%(ok.sum(),(~ok).sum(),s,((abs(x)<.08)&(k%2==0)&ok).sum(),((abs(x)<.08)&(k%2==1)&ok).sum(),2014.938+(t.min())/365.25,2014.938+t.max()/365.25))
    pickle.dump((Q,R,G,T0,P),open('d/times.pkl','wb'))
    w=csv.writer(open('tess_times.csv','w'),lineterminator='\n'); w.writerow('source,halfcycle,btjd,oc_min,err_min,depth'.split(',')); [w.writerow([r[0],r[1],'%.5f'%r[2],'%.3f'%r[3],'%.3f'%r[4],'%.3f'%r[5]]) for r in R]
