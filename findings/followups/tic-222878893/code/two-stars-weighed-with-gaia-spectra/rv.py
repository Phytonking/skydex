"""Speeds of both stars from all 43 Gaia spectra at once. Each spectrum = smooth level x (1 - lines of star 1 - lines of star 2); same line shapes in all dates. Star 1 is the one hidden at tA."""
import sys,numpy as np,lines as L
from scipy.optimize import least_squares
from multiprocessing import Pool
D=L.load(); C0=L.C0; LN=(8500.35,8544.44,8664.52); T=np.array([d[0] for d in D]); W=[d[2][:,0] for d in D]; Y=[]; E=[]; B=[]
for t,b,a in D:
    y=a[:,1]/np.median(a[:,1]); e=a[:,2]/np.median(a[:,1]); x=(a[:,0]-8580)/110; Y.append(y); E.append(e); B.append(np.c_[np.ones(len(x)),x,x*x,x**3])
CH=np.array([np.median(np.abs(np.diff(y/e)))*1.4826/1.414 for y,e in zip(Y,E)])
P,T0=33.27789,2773.5000; EC,ES=.31547,-.22127
def shape(t,ec,es): L.P,L.T0=P,T0; return L.shape(t,ec,es)
def prof(w,v,A,s,h,g):
    o=0
    for l,a in zip(LN,A): x=(w/(l*(1+v/C0))-1)*C0; o=o+a*((1-h)*np.exp(-.5*(x/s)**2)+h/(1+(x/g)**2))
    return o
# K1 K2 gamma strength of 3 lines (sum of stars), share of star 2, widths, wing share, wing width
P0=np.array([48,52,0,.5,.7,.6,.45,18,18,.3,60.]); XS=np.array([2,2,2,.1,.1,.1,.05,3,3,.1,20]); LO=np.array([-150,-150,-60,.02,.02,.02,0,4,4,0,15]); HI=np.array([150,150,60,2,2,2,1,60,60,.9,400])
def res(p,s,idx,Y=Y,orb=None):
    if orb is not None: s=shape(T,*orb)
    o=[]
    for i in idx:
        A=p[3:6]; m=(1-p[6])*prof(W[i],p[2]+p[0]*s[i],A,p[7],p[9],p[10])+p[6]*prof(W[i],p[2]-p[1]*s[i],A,p[8],p[9],p[10]); w=1/E[i]; X=B[i]*(1-m)[:,None]*w[:,None]; y=Y[i]*w; o.append(y-X@np.linalg.lstsq(X,y,rcond=None)[0])
    return np.concatenate(o)
def fit(p,s,idx,Y=Y,free=False,n=25):
    if free:
        f=lambda q:res(q[:11],None,idx,Y,q[11:13]); r=least_squares(f,np.r_[p,EC,ES] if len(p)==11 else p,bounds=(np.r_[LO,-.9,-.9],np.r_[HI,.9,.9]),x_scale=np.r_[XS,.03,.03],loss='soft_l1',f_scale=3,max_nfev=n)
    else: r=least_squares(lambda q:res(q,s,idx,Y),p,bounds=(LO,HI),x_scale=XS,loss='soft_l1',f_scale=3,max_nfev=n)
    return 2*r.cost,r.x
S0=shape(T,EC,ES); ALL=np.arange(len(T))
def mass(k1,k2,e=np.hypot(EC,ES),inc=89.64): q=1.0361e-7*(1-e*e)**1.5*(k1+k2)**2*P/np.sin(np.radians(inc))**3; return q*k2,q*k1
def boot(k): r=np.random.default_rng(k); return fit(BEST,S0,r.integers(0,len(T),len(T)),n=12)[1]
def shuf(k): r=np.random.default_rng(k); s=r.permutation(S0); a=min((fit(np.r_[k1,k2,BEST[2:]],s,ALL,n=10) for k1,k2 in ((20,20),(50,50))),key=lambda v:v[0]); return a[0]
def sim(k):
    r=np.random.default_rng(k); y=[]
    for i in ALL: m=(1-BEST[6])*prof(W[i],BEST[2]+48*S0[i],BEST[3:6],BEST[7],BEST[9],BEST[10])+BEST[6]*prof(W[i],BEST[2]-56*S0[i],BEST[3:6],BEST[8],BEST[9],BEST[10]); y.append(1-m+r.normal(0,1,len(W[i]))*E[i]*CH[i])
    return fit(BEST,S0,ALL,y,n=12)[1]
def sw(a): return fit(a,S0,ALL)
BEST=np.load('d/rv.npy') if len(sys.argv)>1 or __name__!='__main__' and __import__('os').path.exists('d/rv.npy') else None
if __name__=='__main__':
    if BEST is None:
        print('noise in units of the given errors: %.2f; points'%np.median(CH),sum(map(len,Y)))
        with Pool(9) as p: R=sorted(p.map(sw,[np.r_[a,b,P0[2:6],.35+.2*(a>b),P0[7:]] for a,b in ((40,60),(50,50),(60,40),(30,30),(80,60),(70,20),(20,70),(15,15),(55,48))],chunksize=1),key=lambda v:v[0])
        for c,q in R: print('%.1f'%c,np.round(q,3))
        q=R[0][1]; np.save('d/rv.npy',q); z=np.r_[0,0,q[2:]]
        def ff(v): return res(np.r_[0,0,v],S0,ALL)
        r=least_squares(ff,q[2:],bounds=(LO[2:],HI[2:]),x_scale=XS[2:],loss='soft_l1',f_scale=3,max_nfev=25); print('no motion %.1f'%(2*r.cost)); c,f=fit(q,None,ALL,free=True); print('orbit shape free: %.1f'%c,np.round(f,4),'e %.3f w %.1f (light: .385, -35.0)'%(np.hypot(*f[11:]),np.degrees(np.arctan2(f[12],f[11])))); print('masses star 1 %.3f, star 2 %.3f'%mass(q[0],q[1]))
    elif sys.argv[1]=='boot':
        with Pool(9) as p: b=np.array(p.map(boot,range(63),chunksize=1))
        np.save('d/boot.npy',b); m=np.array([mass(x[0],x[1]) for x in b]); f=lambda v:'%.3f (95%%: %.3f to %.3f)'%(np.median(v),*np.percentile(v,[2.5,97.5])); print('redrawn spectra: K1',f(b[:,0]),'K2',f(b[:,1]),'system',f(b[:,2]),'share of star 2 in the lines',f(b[:,6]),'M1',f(m[:,0]),'M2',f(m[:,1]),'M2/M1',f(m[:,1]/m[:,0]),'widths',f(b[:,7]),f(b[:,8]))
    elif sys.argv[1]=='ctl':
        with Pool(9) as p: v=p.map(shuf,range(27),chunksize=1); x=np.array(p.map(sim,range(18),chunksize=1))
        print('shuffled dates, misfit: best %.0f median %.0f'%(min(v),np.median(v))); print('made-up spectra with K 48 / 56: found %.1f+-%.1f and %.1f+-%.1f'%(x[:,0].mean(),x[:,0].std(),x[:,1].mean(),x[:,1].std()))
