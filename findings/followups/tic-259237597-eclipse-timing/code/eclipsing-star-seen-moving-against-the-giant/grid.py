"""Swing maps of the faint star, with the giant's speed and line depth free in every spectrum."""
from faint import *
import faint
def loosen(D0,g,shift=None):
    """adds the giant's small shift and its line depth to the free terms of every spectrum"""
    o=[]
    for j,(lw,W,Q,q) in enumerate(D0):
        i,f=rows(lw,G0+KG*W_[j]);s=g[i]*(1-f)+g[i+1]*f;d=np.gradient(s,lw);y=q;u=(lw-lw.mean())/np.ptp(lw)
        Q2=np.linalg.qr(np.c_[Q,s*W,d*W/C*10])[0];o.append((lw,W,Q2,y-Q2@(Q2.T@y)))
    return o
def prep(D0,sel=None):
    F=Free(sel,D=D0)
    L=loosen(D0,F.g);return L
def Fr(D0,sel=None):
    L=prep(D0,sel);return Free(sel,D=L),L
KAs=np.arange(-120,121,8.);KPs=np.arange(-60,61,6.)
def job(a):
    n,b,sel=a;F,_=Fr(D,sel);T=tpl(n,b);return a[:2],np.array([[F.one(vA(x,y),T)[0] for y in KPs] for x in KAs]),F.c0
if __name__=='__main__':
    with Pool(9) as p:R=p.map(job,[(n,b,None) for n in('F2','F5','F7','F9','G2','G8') for b in(10,25,45)],1)
    SC=R[0][2]/NP;print('chi2/n',SC)
    for a,Z,c in R:
        Z=Z/SC;i,j=np.unravel_index(Z.argmax(),Z.shape);m=abs(KAs[i])
        print(a,'best gain %.0f at KA %.0f KP %.0f'%(Z[i,j],KAs[i],KPs[j]),'| mirror (-KA) best %.0f'%Z[::-1][i].max(),'| along KP at best KA:',' '.join('%d:%.0f'%(k,z) for k,z in zip(KPs[::2],Z[i][::2])))
