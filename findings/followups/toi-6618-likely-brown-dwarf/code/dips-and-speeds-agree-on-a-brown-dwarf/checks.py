"""TOI-6618: planted dips, other choices, odd and even, dip times, empty places, which star dims, shuffled speeds"""
import glob,re,sys,numpy as np,fit as F,lc as L,orb
from cfg import C as Q
from scipy.optimize import minimize
from multiprocessing import Pool
K,B,RH,P,T=.0514,.35,.30,35.78848,2997.4613; T0=F.T00; PR=(.30,.04); G=P/Q['P']
def best(S,pri):
    F.PRI=pri; x0=np.array([1,-30,K/F.ST[2],B/.15,np.log(RH)/.15,F.U[0]/.07,F.U[1]/.07]); m=minimize(lambda p:(lambda l:-l if np.isfinite(l) else 1e9)(F.lp(p*F.ST,S)),x0,method='Nelder-Mead',options=dict(maxiter=700,xatol=.02,fatol=.03,initial_simplex=np.vstack([x0,x0+np.diag([1,4,1,1,1,.8,.8])]))); return m.x*F.ST
def amp(S):
    a=b=0.
    for g in S: x=g['t']-T-g['n']*P-(F.T00-T0); d=F.dip(x,K,B,RH,*F.U,1200); Y=np.linalg.lstsq(g['X'],np.c_[g['y'],-d],rcond=None)[0]; r=np.c_[g['y'],-d]-g['X']@Y; a+=(r[:,0]*r[:,1]).sum()/g['sd']**2; b+=(r[:,1]**2).sum()/g['sd']**2
    return a/b*K*K*1e6,K*K*1e6/np.sqrt(b)
def job(a):
    kind,x=a; F.T00=T0
    if kind=='set': return a,best(F.segs(x[0],deg=x[1],half=x[2]),PR)
    F.T00=T0+x*P
    if kind=='empty': S=F.segs('small'); r=(*amp(S),len(S)); F.T00=T0; return a,r
    D={k:v.copy() for k,v in np.load('d/lc6618.npz').items()}
    for s in F.SH:
        t=D[f'{s}_t']; u=(t-T-x*P+P/2)%P-P/2; D[f'{s}_small']*=1-F.SH[s]['small']*F.dip(u,K,B,RH,*F.U,max(301,F.EXP[s]),P=P)
    S=F.segs('small',D=D); r=best(S,PR); F.T00=T0; return a,r
if __name__=='__main__':
    J=[('set',x) for x in (('small',2,.62),('small',1,.62),('small',3,.62),('small',2,.5),('large',2,.62),('huge',2,.62))]+[('plant',f) for f in np.r_[.08:.44:8j,.56:.92:8j]]+[('empty',f) for f in np.r_[.05:.45:10j,.5,.55:.95:10j]]
    with Pool(9) as p: O=p.map(job,J,chunksize=1)
    for a,z in O:
        if a[0]=='set': print(a[1],'size ratio %.4f track %.2f density %.3f'%(z[2],z[3],np.exp(z[4])))
    z=np.array([z[2] for a,z in O if a[0]=='plant']); print('planted %.4f at 16 places: back as %.4f, scatter %.4f'%(K,z.mean(),z.std(ddof=1))); e=np.array([z for a,z in O if a[0]=='empty' and a[1]!=.5]); print('20 empty places: depth (size^2) mean %.0f scatter %.0f error %.0f ppm; half an orbit later %.0f +- %.0f'%(e[:,0].mean(),e[:,0].std(ddof=1),e[:,1].mean(),*[z for a,z in O if a==('empty',.5)][0][:2]))
    S=F.segs('small'); n=np.array([g['n'] for g in S]); e=np.array([amp([g]) for g in S]); w=1/e[:,1]**2; m=(e[:,0]*w).sum()/w.sum(); print('dips used:',len(n),[int(x) for x in n]); print('all dips size^2 %.0f +- %.0f, single dips chi2 %.1f for %d'%(m,1/np.sqrt(w.sum()),((e[:,0]-m)**2*w).sum(),len(n)-1)); f=lambda k:((e[k,0]*w[k]).sum()/w[k].sum(),1/np.sqrt(w[k].sum())); a,b=f(n%2==0),f(n%2!=0); print('even %.0f +- %.0f, odd %.0f +- %.0f'%(*a,*b))
    # which star dims: star 30 arcsec away
    from astropy.wcs import WCS; from astropy.io import fits
    R=[]
    for g in S:
        f=glob.glob(f"d/tc_6618_{g['s']}/*.fits")[0]; s,t,_,bg,C,rr,dt=L.load(f); w_=WCS(fits.open(f)[2].header); p1=np.array(w_.all_world2pix(L.RA,L.DE,0),float); p2=np.array(w_.all_world2pix(84.898776,-59.000794,0),float); sep=np.hypot(*(p2-p1)); u=(p2-p1)/sep; x=t-T-g['n']*P; M=np.median(C,0); i1=np.abs(x)<.14; o=(np.abs(x)>.21)&(np.abs(x)<.5)
        X=np.vander(x[o],3); d=np.zeros((11,11))
        for i in range(11):
            for j in range(11): c=np.linalg.lstsq(X,C[o,i,j],rcond=None)[0]; d[i,j]=(np.vander(x[i1],3)@c-C[i1,i,j]).mean()
        yy,xx=np.mgrid[:11,:11]; one=np.exp(-.5*((xx-p1[0])**2+(yy-p1[1])**2)/.75**2); two=np.exp(-.5*((xx-p2[0])**2+(yy-p2[1])**2)/.75**2); near=(rr<3.5); A=np.c_[one[near],two[near],np.ones(near.sum())]; z=np.linalg.lstsq(A,d[near],rcond=None)[0]; z2=np.linalg.lstsq(A,M[near],rcond=None)[0]; R.append(z[:2]/z2[0])
    R=np.array(R)*1e6; m=np.median(R,0); er=1.2533*1.4826*np.median(np.abs(R-m),0)/np.sqrt(len(R)); print('light lost at TOI-6618: %.0f +- %.0f; at the star 30 arcsec away: %.0f +- %.0f (ppm of TOI-6618)'%(m[0],er[0],m[1],er[1]))
    # shuffled speeds
    s=orb.F('v','e'); EW=[orb.base(s['t'],e,w) for e in np.arange(0,.6,.05) for w in range(0,360,15)]; W=1/(s['e']**2+.05**2)
    def left(y): return min((lambda X:(((y-X@np.linalg.solve((X*W[:,None]).T@X,(X*W[:,None]).T@y))**2)*W).sum())(np.c_[q,np.ones(12)]) for q in EW)
    r=np.random.default_rng(4); real=left(s['v']); h=[left(s['v'][r.permutation(12)]) for _ in range(1000)]; print('speeds: chi2 of the real order %.1f; best of 1000 shuffled orders %.0f'%(real,min(h)))
