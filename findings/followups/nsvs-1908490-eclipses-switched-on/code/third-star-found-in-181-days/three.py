"""TESS times, Gaia brightness and Gaia positions on one oval orbit of the pair around a third star: same period, ovalness and time of closest approach; direction and size free for times and for positions. Misfit against ovalness and period."""
import sys
from joint import *
import gaia
from ap import load as al,base,fit as afit
AD=al('X','d/nsvs');AX=base(AD);ap_,aC,ar,an=afit(AX,AD[:,3],AD[:,4]);at=(AD[:,0]+7.5)*365.25-1802.5;AW=1/np.hypot(AD[:,4],an)
AW=AW*(abs(ar*AW)<5);AS,AK=np.sin(AD[:,1]),np.cos(AD[:,1]);AC0=((ar*AW)**2).sum()
def pos(P2,e,Tp,full=False):
    X,Y=kep(at,P2,e,Tp);A=np.c_[AX,AS*X,AS*Y,AK*X,AK*Y]*AW[:,None];z=np.linalg.lstsq(A,AD[:,3]*AW,rcond=None)[0];c=((AD[:,3]*AW-A@z)**2).sum();return (c,z) if full else c
def tot(x,sT=.2,parts=False):
    P2,a,b=x;e=np.hypot(a,b)
    if e>.9 or P2<20:return 1e9
    o=ofit(x,full=True);Tp=o[5];q=pos(P2,e,Tp);tt=o[3]@o[3]*(.1/sT)**2;g=o[2]@o[2];return (g,tt,q) if parts else g+tt+q
def go(a):
    P0,e=a;o=None
    for th in np.arange(0,6.2,.7):
        f=lambda z:tot((z[0],e*np.cos(z[1]),e*np.sin(z[1])));r=minimize(f,[P0,th],method='Nelder-Mead',options=dict(initial_simplex=[[P0,th],[P0+.7,th],[P0,th+.35]],xatol=2e-3,fatol=.05,maxiter=90))
        if o is None or r.fun<o.fun:o=r
    return e,(o.x[0],e*np.cos(o.x[1]),e*np.sin(o.x[1])),o.fun
if __name__=='__main__':
    gaia.SB[:]=.2;SB[:]=.1
    print('no orbit in the positions: %.1f'%AC0)
    with Pool(9) as q:
        for e,x,c in q.imap(go,[(181.,e) for e in(.01,.1,.2,.3,.4,.5,.6,.7,.8)],1):g,tt,z=tot(x,parts=True);print('e %.2f total %.1f (Gaia light %.1f, TESS %.1f, positions %.1f)'%(e,c,g,tt,z),say(x,c),flush=True)
