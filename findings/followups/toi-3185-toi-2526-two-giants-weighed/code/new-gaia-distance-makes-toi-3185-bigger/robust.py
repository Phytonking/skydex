"""Planted dips in both stars (full fits), and other trends and apertures. A: the star density is used. B (TOI-2526): the density is left free, to see how often a round orbit looks like the real one"""
import numpy as np,fit as F
from cfg import C as Q,S as NS
from scipy.optimize import minimize
from multiprocessing import Pool
PR=(.137,.018) if NS=='3185' else (.458,.055); PL=(.0642,.896,.1446) if NS=='3185' else (.0790,.25,.458); P1=3.560120 if NS=='3185' else 8.011399
def best(S,pri):
    F.PRI=pri; b=None
    for b0 in ((.88,.6) if NS=='3185' else (.3,.55)):
        x0=np.array([.5,1,Q['k']/F.ST[2],b0/.15,np.log(PR[0])/.15,F.U[0]/.07,F.U[1]/.07]); m=minimize(lambda p:(lambda l:-l if np.isfinite(l) else 1e9)(F.lp(p*F.ST,S)),x0,method='Nelder-Mead',options=dict(maxiter=600,xatol=.02,fatol=.03,initial_simplex=np.vstack([x0,x0+np.diag([1,1,1,-.5 if b0>.5 else .5,1,.8,.8])])))
        if b is None or m.fun<b.fun: b=m
    return b.x*F.ST
def job(a):
    kind,x=a; T=F.T00
    if kind=='set': ap,deg,half=x; return a,best(F.segs(ap,deg=deg,half=half),PR)
    f,pri=x; D={k:v.copy() for k,v in np.load(f'd/lc{NS}.npz').items()}; T2=T+F.P0*f
    for s in F.EXP: t=D[f'{s}_t']; u=(t-T2+F.P0/2)%P1-F.P0/2; D[f'{s}_small']*=1-F.SH[s]['small']*F.dip(u,*PL,*F.U,max(301,F.EXP[s]),P=P1)
    F.T00=T+F.P0*f
    try: return a,best(F.segs('small',D=D),pri)
    finally: F.T00=T
if __name__=='__main__':
    h=Q['half']; J=[('set',x) for x in (('small',2,h),('small',1,h),('small',3,h),('small',2,h*.8),('large',2,h),('huge',2,h))]; fr=np.r_[.14:.4:6j,.6:.86:6j] if NS=='2526' else np.r_[.17:.4:6j,.6:.83:6j]; J+=[('plant',(f,PR)) for f in fr]+[('plant',(f,None)) for f in fr]
    with Pool(5) as p: O=p.map(job,J,chunksize=1)
    for a,z in O:
        if a[0]=='set': print(NS,a[1],'size ratio %.4f track %.3f density %.3f'%(z[2],z[3],np.exp(z[4])))
    for pri,n in ((PR,'density used'),(None,'density free')): z=np.array([z for a,z in O if a[0]=='plant' and a[1][1]==pri]); print(NS,'planted size %.4f density %.3f, %d places,'%(PL[0],PL[2],len(z)),n,': size %.4f scatter %.4f; density %s'%(z[:,2].mean(),z[:,2].std(ddof=1),' '.join('%.2f'%x for x in np.sort(np.exp(z[:,4])))))
