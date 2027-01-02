"""The 1.04-day pattern in the TESS light of QX Cas: its shape, and its time of arrival in every sector (half a sector), on one steady clock."""
import numpy as np,pickle
from lc import raw,SS
from scipy.optimize import minimize_scalar
def clean(s,rad=2.):
    t,f,b=raw(s,rad);f=f/np.median(f);o=[]
    for q in np.split(np.arange(len(t)),np.where(np.diff(t)>.4)[0]+1):
        if len(q)<20 or np.ptp(t[q])<4:continue
        q=q[(t[q]>t[q[0]]+.3)&(t[q]<t[q[-1]]-.1)];m=np.floor(t[q]/(1/48)).astype(int);u=np.unique(m);o.append((np.array([t[q][m==x].mean() for x in u]),np.array([f[q][m==x].mean() for x in u])))
    return o
NH=8;TR=2700.
LOW=[.16654,.33307,.49961,.583,.66614]
def design(t,F0,nh=NH):
    a=2*np.pi*(t-TR)*F0;return np.concatenate([np.c_[np.cos(k*a),np.sin(k*a)] for k in range(1,nh+1)],1)
def slow(t,lo=LOW):
    u=(t-t.mean())/10;return np.c_[np.ones(len(t)),u,u*u,u**3,np.concatenate([np.c_[np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)] for f in lo],1)]
def parts():
    P=[]
    for s in SS:
        for t,f in clean(s):P.append((s,t,f/np.median(f)))
    return P
def residual(P):
    """each stretch with its own slow part taken out of data and model alike"""
    o=[]
    for s,t,f in P:
        q,_=np.linalg.qr(slow(t));r=f-q@(q.T@f);ok=abs(r)<5*1.48*np.median(abs(r));t,f=t[ok],f[ok];q,_=np.linalg.qr(slow(t));o.append((s,t,f-q@(q.T@f),q))
    return o
def joint(R,F0,sh=None):
    A=[];y=[]
    for i,(s,t,r,q) in enumerate(R):X=design(t-(sh[i] if sh is not None else 0),F0);A.append(X-q@(q.T@X));y.append(r)
    A=np.concatenate(A);y=np.concatenate(y);c=np.linalg.lstsq(A,y,rcond=None)[0];return c,((y-A@c)**2).sum(),(y**2).sum()
if __name__=='__main__':
    P=parts();R=residual(P);print('stretches',[(s,round(t.mean(),1),len(t)) for s,t,r,q in R])
    G=np.arange(.9575,.9605,2e-5);C=np.array([joint(R,g)[1] for g in G]);i=C.argmin();yy=joint(R,G[i])[2];print('steady clock: best frequency %.5f/d = %.6f d; scatter %.5f -> %.5f'%(G[i],1/G[i],(yy/sum(len(r[1]) for r in R))**.5,(C[i]/sum(len(r[1]) for r in R))**.5))
    # shape from joined fit with free shifts, repeated
    F0=G[i];sh=np.zeros(len(R))
    for it in range(8):
        c,_,_=joint(R,F0,sh);n=[];E=[]
        for j,(s,t,r,q) in enumerate(R):
            g=np.arange(-.09,.0901,.001);v=[]
            for d in g:
                X=design(t-d,F0)@c;X=X-q@(q.T@X);b=(X@r)/(X@X);v.append(((r-b*X)**2).sum())
            v=np.array(v);k=min(max(v.argmin(),1),len(g)-2);h=(v[k-1]-v[k+1])/2/(v[k-1]-2*v[k]+v[k+1]);n.append(g[k]+h*.001);s2=v.min()/(len(r)-25)*2.5;E.append((2*s2/((v[k-1]-2*v[k]+v[k+1])/1e-6))**.5)
        sh=np.array(n);sh-=np.average(sh)
    T=np.array([r[1].mean() for r in R])
    for a,b,e,r in zip(T,sh,E,R):print('sector %d day %.1f pattern late by %+.1f +- %.1f min'%(r[0],a,b*1440,e*1440))
    c,C1,_=joint(R,F0,sh);ph=np.linspace(0,1,49);m=design(TR+ph/F0,F0)@c;print('shape (%):',' '.join('%.2f'%(100*x) for x in m));pickle.dump((T,sh*1440,np.array(E)*1440,F0,c),open('short.pkl','wb'))
