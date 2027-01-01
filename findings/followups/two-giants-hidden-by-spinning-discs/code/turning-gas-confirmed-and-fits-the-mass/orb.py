"""Own orbits from the spectra outside eclipse, with no model star: shift every spectrum by a trial orbit, average, and see how well the average fits. Calcium out, calcium alone, or nitrogen alone"""
import sys,numpy as np,load as L
from scipy.optimize import minimize
from multiprocessing import Pool
PER=dict(A=391.87,B=299.38); MID=dict(A=379.26,B=170.92); HALF=dict(A=50.,B=42.)
CA=(8500.4,8544.4,8664.5); W=L.W
def mask(kind):
    ca=np.min([np.abs(W-c) for c in CA],0); pas=(np.abs(W-8600.75)<16)|(np.abs(W-8472)<0)
    return dict(noCa=((W>8556)&(W<8650))|((W>8676)&(W<8693)),Ca=ca<2.2,N=(W>8676)&(W<8693),H=(W>8580)&(W<8622),all=(W>8480)&(W<8693))[kind]
def kep(t,P,tc,ex,ey):
    """speed shape of the star; tc = middle of the eclipse (companion in front); ex=e cos w, ey=e sin w (w of the star)"""
    e=min(np.hypot(ex,ey),.9); w=np.arctan2(ey,ex); nu0=np.pi/2-w   # companion in front: the star is at the far side, nu+w = 90 deg
    E0=2*np.arctan2(np.sqrt(1-e)*np.sin(nu0/2),np.sqrt(1+e)*np.cos(nu0/2)); M0=E0-e*np.sin(E0); M=2*np.pi*(t-tc)/P+M0; E=M+e*np.sin(M)
    for _ in range(25): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(nu+w)+e*np.cos(w)
def prep(s):
    t,Y,E=L.spec(s); x=(t-MID[s]+PER[s]/2)%PER[s]-PER[s]/2; c=np.linspace(-1,1,len(W)); good=[]
    for i in range(len(t)):
        r=np.abs(np.diff(Y[i])); flat=(r<1e-6).sum(); good.append(flat<40)
        B=np.vander(c,3); k=np.min([np.abs(W-a) for a in (8502,8546,8600,8666,8473)],0)>11; k&=W<8676; q=np.linalg.lstsq(B[k],Y[i][k],rcond=None)[0]; Y[i]/=B@q; E[i]/=B@q
    g=np.array(good); return t[g],x[g],Y[g],E[g]
def shift(y,v): return np.interp(L.LG,L.LG-v/L.C,y)   # takes off speed v
def chi(p,s,D,kind,tie=True,full=False):
    t,x,Y,E=D; K,ex,ey,dt=p; v=K*kep(t,PER[s],MID[s]+dt,ex,ey); m=mask(kind); A=np.array([shift(y,a) for y,a in zip(Y,v)]); S=np.array([shift(y,a) for y,a in zip(E,v)]); w=1/S[:,m]**2; A=A[:,m]; T=(A*w).sum(0)/w.sum(0); c=np.ones(len(t))
    for _ in range(2): c=((A*T*w).sum(1)/(T*T*w).sum(1))[:,None]; T=(A/c*w).sum(0)/w.sum(0)
    r=((A-c*T)**2*w); 
    if full: return r.sum(),T,r.sum(1)/m.sum()
    return r.sum()+(dt/3)**2+((np.hypot(ex,ey)/.7)**40)+max(0,abs(K)-110)**2*10
def fit(s,D,kind,p0=None):
    b=None
    for st in ([(55,0,0,0),(50,.2,.1,0),(50,-.2,.1,0),(50,.1,-.25,0)] if p0 is None else [p0]):
        for sc in ((6,.12,.12,2),):
            r=minimize(chi,st,args=(s,D,kind),method='Nelder-Mead',options=dict(initial_simplex=np.vstack([st]+[np.array(st)+np.eye(4)[i]*sc[i] for i in range(4)]),xatol=.02,fatol=.05,maxfev=350))
            if b is None or r.fun<b.fun: b=r
    return b.x,b.fun
def job(a):
    s,kind,k=a; D=prep(s); o=np.abs(D[1])>HALF[s]+3; D=tuple(d[o] for d in D); n=len(D[0])
    if k: i=np.random.default_rng(k).integers(0,n,n); D=tuple(d[i] for d in D)
    p,c=fit(s,D,kind,None if k==0 else tuple(START[s,kind])); return s,kind,k,p,c,chi((0,0,0,0),s,D,kind),n,mask(kind).sum()
fm=lambda K,P,e:1.0361e-7*K**3*P*(1-e*e)**1.5
if __name__=='__main__':
    KN=('noCa','Ca','N','H')
    with Pool(9) as p:
        R=p.map(job,[(s,k,0) for s in 'AB' for k in KN],chunksize=1); START={(r[0],r[1]):r[3] for r in R}; np.save('d/start.npy',START,allow_pickle=True)
    with Pool(9) as p: Q=p.map(job,[(s,k,b) for s in 'AB' for k in KN for b in range(1,31 if k!='noCa' else 61)],chunksize=2)
    for r in R:
        e=np.hypot(r[3][1],r[3][2]); b=np.array([q[3] for q in Q if q[:2]==r[:2]]); be=np.hypot(b[:,1],b[:,2]); f=fm(b[:,0],PER[r[0]],be); print('%s %-5s %d spectra: swing %.1f (68%%: %.1f to %.1f) km/s, stretch %.2f (%.2f to %.2f), squares left %.0f of %d, standing still %.0f | mass function %.1f, 95%% above %.1f'%(r[0],r[1],r[6],r[3][0],*np.percentile(b[:,0],[16,84]),e,*np.percentile(be,[16,84]),r[4],r[6]*r[7],r[5],fm(r[3][0],PER[r[0]],e),np.percentile(f,5)),np.round(r[3],2))
