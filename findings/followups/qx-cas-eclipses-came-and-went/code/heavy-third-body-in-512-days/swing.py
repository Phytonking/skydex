"""Do Gaia's 17 spectra show the pair swinging on the 512-day orbit? Two free spectra on the 6-day orbit, plus w times the swing the positions foretell (w=1: third star dark)."""
import numpy as np
from multiprocessing import Pool
from qx import *
from outer import S,kepl,elements
from ap import load as pl
s=S(pl('X','d/qx'));x=(511.7,.107,1166.4);z=s.lin(x,1e-3)[0];a,i,w,O=elements(z);par=.298
def V(t):
    M=2*np.pi*(t-x[2])/x[0];M=(M+np.pi)%(2*np.pi)-np.pi;E=M.copy()
    for _ in range(30):E=E-(E-x[1]*np.sin(E)-M)/(1-x[1]*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+x[1])*np.sin(E/2),np.sqrt(1-x[1])*np.cos(E/2));K=2*np.pi*a/par*1.495979e8/(x[0]*86400)*np.sin(np.radians(i))/np.sqrt(1-x[1]**2);ww=np.radians(w);return K*(np.cos(nu+ww)+x[1]*np.cos(ww))
t,D=load('d/qx');v=V(t)
def f(q,u,free):
    K1,K2,h,k,dt=q[:5];g=q[5] if free else 0.
    if np.hypot(h,k)>.6 or min(K1,K2)<30 or max(K1,K2)>350 or abs(g)>8:return 1e9
    c=sh(t,h,k,dt);return chi(t,D,K1*c+g*u,-K2*c+g*u,'free')
def job(a):
    dt,K,u,free=a;q=np.array([K,K*1.2,-.1,.1,dt]+([0.] if free else []));n=len(q);st=[25,25,.07,.07,.15,1.][:n];r=minimize(f,q,args=(u,free),method='Nelder-Mead',options=dict(initial_simplex=np.array([q]+[q+np.eye(n)[j]*st[j] for j in range(n)]),xatol=3e-3,fatol=.05,maxiter=450));return r.fun,r.x
if __name__=='__main__':
    print('foretold swing at the spectra',np.round(v,1),flush=True)
    ST=[(d,K) for d in np.arange(0,6,1.) for K in(130.,200.)];U=[(v,False),(v,True),(-v,True)];g=np.random.default_rng(4)
    for _ in range(6):U.append((v[g.permutation(len(v))],True))
    L=['no swing','swing free','same, sign turned']+['dates shuffled']*6
    with Pool(9) as p:
        R=[None]*len(U);J=[(d,K,u,fr) for u,fr in U for d,K in ST]
        for n,r in enumerate(p.imap(job,J,1)):
            i=n//len(ST)
            if R[i] is None or r[0]<R[i][0]:R[i]=r
            if n%len(ST)==len(ST)-1:print(L[i],'misfit %.1f'%R[i][0],' '.join('%.2f'%q for q in R[i][1]),flush=True)
