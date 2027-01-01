"""TIC 9458494: two sets of lines in the 37 single Gaia DR4 spectra?  A = eclipsed star (6.045-d circle, phase from the TESS eclipses), C = third star; both also move on the wide orbit."""
import sys,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
from spectra import load,tpl,C,kep
P1,T1=6.0452442,4022.626774
O_=load('T');t=np.array([o[0] for o in O_]);D=[o[1] for o in O_];NP=sum(len(d[0]) for d in D)
def res(vs,Ts,sel=None):
    """common strengths of all stars solved exactly; returns residual vector, strengths"""
    n=len(vs);idx=range(len(D)) if sel is None else sel;X=[];y=[]
    for j in idx:
        lw,W,Q,q=D[j];U=np.array([np.interp(lw-v[j]/C,*T)*W for v,T in zip(vs,Ts)]).T;X.append(U-Q@(Q.T@U));y.append(q)
    X=np.vstack(X);y=np.concatenate(y);a=np.linalg.lstsq(X,y,rcond=None)[0];return y-X@a,a
S1=np.sin(2*np.pi*(t-T1)/P1)
def vel(q,P2=402.47):
    """q: gamma, K_A (6 d), K_pair (wide), K_C, e cos w, e sin w, T(periastron, turns) ; positive K_A: eclipsing body in front at the eclipse"""
    g,KA,KP,KC,h,k,T=q;e=min(np.hypot(h,k),.9);w=np.arctan2(k,h);W=kep(t,P2,e,w,T*P2);return g-KA*S1+KP*W,g-KC*W
def go(a):
    nA,bA,nC,bC,q0,fixe=a;Ts=[tpl(nA,bA),tpl(nC,bC)]
    f=(lambda z:res(vel(np.r_[z[:4],0,0,z[4]]),Ts)[0]) if fixe else (lambda z:res(vel(z),Ts)[0])
    z0=np.r_[q0[:4],q0[6]] if fixe else q0;r=least_squares(f,z0,x_scale=[2,2,3,3,.05] if fixe else [2,2,3,3,.1,.1,.05],diff_step=1e-3,max_nfev=40);z=np.r_[r.x[:4],0,0,r.x[4]] if fixe else r.x;return 2*r.cost,z,res(vel(z),Ts)[1],a[:4]
if __name__=='__main__':
    print('spectra',len(D),'points',NP,'S/N',np.median([np.median(d[1]) for d in D]),'null',sum(d[3]@d[3] for d in D))
    # one star only
    for b in(8,20):
        o=[]
        for K in range(-40,41,5):
            o.append(min((res([g-K*S1],[tpl('F7',b)])[0]**2).sum() for g in range(8,25,2)))
        print('one star, broad',b,dict(zip(range(-40,41,5),np.round(np.array(o)-min(o)))),round(min(o)))
    J=[('F7',10,'F7',10,np.array([16.,K,KP,KC,0,0,T]),True) for K in(-25,-12,12,25,45) for KP,KC in((12,12),(5,20)) for T in(0,.25,.5,.75)]
    with Pool(9) as p:R=sorted(p.map(go,J,chunksize=1),key=lambda r:r[0])
    for r in R[:6]:print('%.1f'%r[0],np.round(r[1],2),np.round(r[2],3))
    print('distinct',sorted({round(r[0]) for r in R})[:12])
    np.save('start.npy',R[0][1])
