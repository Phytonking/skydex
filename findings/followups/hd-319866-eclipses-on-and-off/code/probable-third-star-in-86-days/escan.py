"""How oval? Best misfit of the eclipse times at each ovalness, for the rival periods (light travel + pull, all terms; sectors and kinds of eclipse with free constants), and with the Gaia positions added."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from kep import *
from ap import load,base as pbase,fit as pfit
DD=load('X','d/nsvs');XX=pbase(DD);_,_,rr,nn=pfit(XX,DD[:,3],DD[:,4]);tp=(DD[:,0]+7.5)*365.25-1802.5;WW=1/np.hypot(DD[:,4],nn);OK=abs(rr*WW)<5;ss,cc=np.sin(DD[:,1]),np.cos(DD[:,1])
def pos(P2,e,Tp,y=None,full=False,w=None):
    """chi2 of Gaia positions with a Kepler orbit, four free size constants"""
    y=DD[:,3] if y is None else y;E,v,M=nu(2*np.pi*(tp-Tp)/P2,e);a=np.cos(E)-e;b=np.sqrt(1-e*e)*np.sin(E);A=np.c_[XX,ss*a,ss*b,cc*a,cc*b]*(WW*OK)[:,None];z=np.linalg.lstsq(A,y*WW*OK,rcond=None)[0];r=y*WW*OK-A@z;return (r@r,z) if full else r@r
pos0=(((rr*WW)[OK])**2).sum()
BB={m:np.linalg.qr(base(m)/SG[:,None])[0] for m in('free','mfree')}
def tim(P2,e,Tp,kind='LDE',mode='free',yy=y):
    q=BB[mode];r=yy/SG;r=r-q@(q.T@r);X=terms(t,P2,e,Tp,kind)/SG[:,None];X=X-q@(q.T@X);u,s,_=np.linalg.svd(X,full_matrices=False);u=u[:,s>1e-5*s[0]];return r@r-((u.T@r)**2).sum()
def job(a):
    P0,e,kind,withpos=a;b=None;f=lambda x:tim(x[0],e,x[1],kind)+(pos(x[0],e,x[1]) if withpos else 0) if abs(x[0]-P0)<4 else 1e9
    for T in np.arange(3786,3799,2.):
        for dp in(-.25,.15):
            r=minimize(f,[P0+dp,T],method='Nelder-Mead',options=dict(initial_simplex=[[P0+dp,T],[P0+dp+.3,T],[P0+dp,T+1.2]],maxiter=160,xatol=1e-3,fatol=.02))
            if b is None or r.fun<b.fun:b=r
    return P0,e,kind,withpos,b.fun,*b.x,pos(b.x[0],e,b.x[1])
if __name__=='__main__':
    print('points',len(y),'positions without orbit %.1f'%pos0,'(%d passes)'%OK.sum())
    J=[(p,e,k,w) for k,w in(('L',0),('LDE',0),('L',1),('LDE',1)) for p in(76.55,85.84,97.5,114.) for e in(.1,.3,.45,.6,.7,.8)]
    with Pool(10) as q:R=q.map(job,J,1)
    for k,w in(('L',0),('LDE',0),('L',1),('LDE',1)):
        for p in(76.55,85.84,97.5,114.):print(k,'with positions' if w else 'times only','%.1f d |'%p,' '.join('e%.2f:%.1f(P%.2f,Tp%.1f,pos%.1f)'%(r[1],r[4],r[5],r[6],r[7]) for r in R if r[0]==p and r[2]==k and r[3]==w))
