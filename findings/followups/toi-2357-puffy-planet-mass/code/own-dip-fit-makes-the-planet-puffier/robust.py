"""Best fits with the star density used: trends, apertures, one sector left out, planted dips of known size (full fit each time)"""
import numpy as np,fit as F
from scipy.optimize import minimize
from multiprocessing import Pool
F.PRI=(.353,.047); K,B,RH,T1,P1=.0711,.79,.353,.0009,7.0925
def best(S,T=None):
    b=None
    for k0,b0 in ((.0711,.79),(.077,.83)):
        f=minimize(lambda p:-F.lp(p*F.ST,S) if np.isfinite(F.lp(p*F.ST,S)) else 1e9,np.array([.0008,8e-6,k0,b0,-1.,.25,.29])/F.ST,method='Nelder-Mead',options=dict(maxiter=900,xatol=.02,fatol=.03))
        if b is None or f.fun<b.fun: b=f
    return b.x*F.ST
def job(a):
    kind,x=a; T=F.T00
    if kind=='set': ap,deg,half,skip=x; return a,best(F.segs(ap,deg=deg,half=half,skip=skip))
    f,ap=x; D={k:v.copy() for k,v in np.load('d/lc.npz').items()}; T2=T+T1+F.P0*f
    for s in F.EXP: t=D[f'{s}_t']; u=(t-T2+F.P0/2)%P1-F.P0/2; D[f'{s}_{ap}']*=1-F.dip(u,K,B,RH,.25,.29,max(301,F.EXP[s]))
    F.T00=T+F.P0*f
    try: return a,best(F.segs(ap,D=D))
    finally: F.T00=T
if __name__=='__main__':
    J=[('set',(ap,d,h,())) for ap in ('small','large') for d in (1,2,3) for h in (.25,.33)]+[('set',('small',2,.33,(s,))) for s in F.EXP]+[('plant',(f,ap)) for f in np.r_[.1:.45:8j,.55:.9:8j] for ap in ('small','large')]
    with Pool(9) as p: O=p.map(job,J,chunksize=1)
    for a,z in O:
        if a[0]=='set': print(a[1],'size ratio %.4f track %.3f density %.3f'%(z[2],z[3],np.exp(z[4])))
    for ap in ('small','large'): k=np.array([z[2] for a,z in O if a[0]=='plant' and a[1][1]==ap]); print('planted %.4f, %s aperture, 16 places: mean %.4f scatter %.4f, at or above .0747: %d, above .0766: %d'%(K,ap,k.mean(),k.std(ddof=1),(k>=.0747).sum(),(k>=.0766).sum()))
