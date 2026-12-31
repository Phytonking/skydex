"""Ranges from the fit itself (profiles), crossings covered by TESS, next star passages"""
import glob,numpy as np,data,orb,chk
from scipy.optimize import minimize
from multiprocessing import Pool
def prof(a):
    j,v,inn=a; bst=(9e9,None)
    for s in range(4):
        g=np.random.default_rng(s); q=chk.best[inn].copy(); q[j]=v; free=[i for i in ([0,1,2,3,4,5]+([6,7,8] if inn else [])) if i!=j]; st=np.array([.02,.7,.04,.15,.5,.3,.3,.3,.4])*(1+s); f=lambda x:orb.like(np.r_[[x[free.index(i)] if i in free else q[i] for i in range(9)]],'turn',inn); x=q[free]
        for _ in range(4): S=np.vstack([x]+[x+st[free]*(np.arange(len(free))==i)*g.choice([-1,1]) for i in range(len(free))]); r=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=S,maxiter=2500,xatol=1e-4,fatol=1e-4)); x=r.x
        bst=min(bst,(r.fun,tuple(x)))
    return bst[0]
if __name__=='__main__':
    with Pool(9) as p:
        for inn in (0,1):
            c0=orb.like(chk.best[inn],'turn',inn)
            for j,nm,g,f in ((0,'period',np.arange(143.08,143.34,.02),1),(2,'e',np.r_[np.arange(.24,.6,.03),.7,.8],1),(4,'turn deg/yr',np.arange(.6,5.2,.3)/57.296*100,57.296/100)):
                d=2*(np.array(p.map(prof,[(j,v,inn) for v in g],chunksize=1))-c0); print('inner' if inn else 'clock only',nm,' '.join('%.3g:%.1f'%(v*f,x) for v,x in zip(g,d)),'| below 3.84:',np.round([g[d<3.84].min()*f,g[d<3.84].max()*f],2))
    q=chk.best[1]; Z=np.load('d/srch.npy',allow_pickle=True); print('TESS and the clock:')
    import cand
    for B in (False,True):
        for T in sorted({round(float(chk.when(q,k,B)),2) for k in range(-13,9)}):
            for s,_,b,sd in Z:
                if not .2<sd<1.4: continue
                k=np.abs(b[:,0]-T)<1.8
                if k.sum()<10: continue
                h=np.unique(b[k,0]); i=np.flatnonzero(k)[b[k,3].argmax()]; print('  %s %.1f S%02d covered %.0f%%, best dip %.1f e/s at %+.1f d, score %.1f'%('B' if B else 'A',T,s,100*min(1,len(h)*.125/3.6),b[i,2],b[i,0]-T,b[i,3]))
    print('next passages of each star of the inner pair in front of / behind the third star:')
    from datetime import datetime,timedelta
    for B in (False,True):
        for T in sorted({round(float(chk.when(q,k,B)),2) for k in range(7,14)}):
            if not 11380<T<11720: continue
            g=np.arange(T-3,T+3,.005); x=np.sin(2*np.pi*((g-data.TI)/data.PI)+q[8])*(-1 if B else 1); o=[]
            for K in (q[6],-q[7]): z=g-T-K*x; o+= [(datetime(2000,1,1,12)+timedelta(days=float(g[i])-1545)).strftime('%d %b %Y %Hh') for i in np.flatnonzero(np.sign(z[1:])!=np.sign(z[:-1]))]
            print('  ','B' if B else 'A','%.1f'%T,o)
