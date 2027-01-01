"""Best fits with the star density left free: trends, apertures, one sector left out, planted dips of known size (full fit each time)"""
import numpy as np,fit as F
from scipy.optimize import minimize
from multiprocessing import Pool
F.PRI=None; K,B,RH,T1,P1=.0303,.50,1.06,.0,1.742570
def best(S,T=None):
    b=None
    for k0,b0 in ((.0313,.25),(.033,.6)):
        f=minimize(lambda p:-F.lp(p*F.ST,S) if np.isfinite(F.lp(p*F.ST,S)) else 1e9,np.array([.0003,1e-6,k0,b0,.06,.36,.24])/F.ST,method='Nelder-Mead',options=dict(maxiter=450,xatol=.02,fatol=.03))
        if b is None or f.fun<b.fun: b=f
    return b.x*F.ST
def job(a):
    kind,x=a; T=F.T00
    if kind=='set':
        ap,deg,half,skip=x; F.COR=skip!='raw'
        try: return a,best(F.segs(ap,deg=deg,half=half,skip=() if skip=='raw' else skip))
        finally: F.COR=True
    f,ap=x; D={k:v.copy() for k,v in np.load('d/lc.npz').items()}; T2=T+T1+F.P0*f
    for s in F.EXP: t=D[f'{s}_t']; u=(t-T2+F.P0/2)%P1-F.P0/2; D[f'{s}_{ap}']*=1-F.SH[s][ap]*F.dip(u,K,B,RH,.36,.24,max(301,F.EXP[s]),P=P1)
    F.T00=T+F.P0*f
    try: return a,best(F.segs(ap,D=D))
    finally: F.T00=T
if __name__=='__main__':
    J=[('set',(ap,2,.25,k)) for ap in F.L_AP for k in ((),'raw')]+[('set',('small',d,h,())) for d,h in ((1,.25),(3,.25),(1,.18),(2,.2))]+[('set',('small',2,.25,(s,))) for s in F.EXP]+[('plant',(f,'small')) for f in np.r_[.19:.38:8j,.62:.81:8j]]
    with Pool(9) as p: O=p.map(job,J,chunksize=1)
    for a,z in O:
        if a[0]=='set': print(a[1],'size ratio %.4f track %.3f density %.3f duration %.3f h'%(z[2],z[3],np.exp(z[4]),F.duration(z[2],z[3],np.exp(z[4]))))
    k=np.array([z[2] for a,z in O if a[0]=='plant']); d=np.array([np.exp(z[4]) for a,z in O if a[0]=='plant']); h=np.array([F.duration(z[2],z[3],np.exp(z[4])) for a,z in O if a[0]=='plant']); print('planted %.4f, density %.2f, duration %.3f; 16 places: size %.4f scatter %.4f, density median %.3f (%.2f to %.2f), duration %.3f scatter %.3f; density above 1.6: %d'%(K,RH,F.duration(K,B,RH),k.mean(),k.std(ddof=1),np.median(d),d.min(),d.max(),h.mean(),h.std(ddof=1),(d>1.6).sum()))
