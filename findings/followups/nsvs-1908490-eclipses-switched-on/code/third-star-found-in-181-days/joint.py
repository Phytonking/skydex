"""Third star from TESS and Gaia together: oval outer orbit. For every period, ovalness and time of closest approach the size and direction follow by least squares. Then shuffled Gaia visits at the period found."""
import sys
from gaia import *
from gaia import e as e_
from scipy.optimize import minimize
b0=fit(None,full=True);OK=abs(b0[2])<4*1.48*np.median(abs(b0[2]))
def kep(x,P2,e,Tp):
    M=2*np.pi*(((x-Tp)/P2+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def ofit(x,ok=None,useT=True,useG=True,it=6,jit=.004,wt=None,full=False,flux=None):
    """x = P2, e cos, e sin of the phase of closest approach at day 1500"""
    P2,a,b=x;e=np.hypot(a,b)
    if e>.9 or P2<20:return 1e9
    Tp=1500+P2*np.arctan2(b,a)/2/np.pi;ok=OK if ok is None else ok;F=f if flux is None else flux
    D=lambda q:np.c_[np.ones(len(q)),(q-1500)/1000,np.array(kep(q,P2,e,Tp)).T]
    DG,DT=D(t),D(TB);p=np.zeros(4);sg=np.hypot(e_,jit);W=ok/sg if wt is None else ok/sg*wt**.5;sc=1.
    for _ in range(it):
        T,d,L=setup(DG@p);R=[];r=[]
        if useG:R.append(np.c_[L,(d*sc)[:,None]*DG]*W[:,None]);r.append(F*W)
        if useT:R.append(np.c_[np.zeros((len(TB),6)),DT]/SB[:,None]);r.append((YB-DT@p)/SB)
        R=np.concatenate(R);r=np.concatenate(r);reg=np.c_[np.zeros((4,6)),np.eye(4)*1e-3];z=np.linalg.lstsq(np.r_[R,reg],np.r_[r,np.zeros(4)],rcond=None)[0];p=p+np.clip(z[6:],-15,15);sc=z[1]
    T,d,L=setup(DG@p);l=np.linalg.lstsq(L*W[:,None],F*W,rcond=None)[0];rg=(F-L@l)*W;rt=(YB-DT@p)/SB;c=(rg@rg if useG else 0)+(rt@rt if useT else 0);return (c,p,rg,rt,l,Tp,e) if full else c

def best(P0,**k):
    o=None
    for a,b in((.02,0),(.3,0),(-.3,0),(0,.3),(0,-.3)):
        r=minimize(ofit,[P0,a,b],args=tuple(),method='Nelder-Mead',options=dict(initial_simplex=[[P0,a,b],[P0+.6,a,b],[P0,a+.12,b],[P0,a,b+.12]],xatol=1e-3,fatol=.02,maxiter=250)) if not k else minimize(lambda x:ofit(x,**k),[P0,a,b],method='Nelder-Mead',options=dict(initial_simplex=[[P0,a,b],[P0+.6,a,b],[P0,a+.12,b],[P0,a,b+.12]],xatol=1e-3,fatol=.02,maxiter=250))
        if o is None or r.fun<o.fun:o=r
    return o.x,o.fun
def say(x,c):
    c,p,rg,rt,l,Tp,e=ofit(x,full=True);A,B=p[2:];
    # delay = a sin i/c [ (cosE-e) sin w + sqrt(1-e^2) sinE cos w ]
    K=np.hypot(A,B);w=np.degrees(np.arctan2(A,B))%360;a=K/(499.005/60);f=a**3/(x[0]/365.25)**2
    return 'P %.2f d e %.3f w %.0f Tp %.1f size %.2f min = %.3f au mass function %.3f suns, swing %.1f km/s | chi2 Gaia %.1f TESS %.1f | rest of TESS %.2f min'%(x[0],e,w,Tp,K,a,f,2*np.pi*a*149597870.7/(x[0]*86400*np.sqrt(1-e*e)),rg@rg,rt@rt,(rt*.1).std())
if __name__=='__main__':
    print('no third star: Gaia %.1f TESS %.1f'%((b0[2]*OK)@b0[2],b0[3]@b0[3]))
    with Pool(8) as q:R=q.map(best,[60.,72.6,80.2,90.4,102.9,120.2,143.5,160.,181.3,195.,210.,240.,300.,361.],1)
    for x,c in sorted(R,key=lambda r:r[1]):print('total %.1f'%c,say(x,c),flush=True)
    np.save('orb.npy',sorted(R,key=lambda r:r[1])[0][0])
