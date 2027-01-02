"""What varies in the TESS light of QX Cas: strongest waves in every sector and in all together; 6.005-day shape sector by sector."""
import numpy as np
from lc import raw,P,T0,SS
def clean(s,rad=2.):
    t,f,b=raw(s,rad);f=f/np.median(f);br=np.where(np.diff(t)>.4)[0];o=[]
    for q in np.split(np.arange(len(t)),br+1):
        if len(q)<20 or np.ptp(t[q])<4:continue
        n=max(1,int(round(1/144/np.median(np.diff(t[q])))));q=q[:len(q)//(6)*6]
        # edges of each stretch left out (scattered light)
        q=q[(t[q]>t[q[0]]+.3)&(t[q]<t[q[-1]]-.1)]
        T=t[q];F=f[q];m=np.floor(T/.0417).astype(int);u=np.unique(m);T=np.array([T[m==x].mean() for x in u]);F=np.array([np.median(F[m==x]) for x in u]);X=np.vander((T-T.mean())/5,2);ok=np.ones(len(T),bool)
        for _ in range(4):c=np.linalg.lstsq(X[ok],F[ok],rcond=None)[0];r=F/(X@c)-1;ok=abs(r)<5*1.48*np.median(abs(r))
        o.append((T[ok],r[ok]))
    return o
if __name__=='__main__':
    A=[];G=np.arange(.08,6,.002)
    for s in SS:
        try:o=clean(s)
        except Exception as e:print(s,'failed',e);continue
        t=np.concatenate([x[0] for x in o]);r=np.concatenate([x[1] for x in o]);A.append((s,t,r));y=r.copy();l=[]
        for i in range(6):a=abs(np.exp(-2j*np.pi*np.outer(G,t))@y)*2/len(t);j=a.argmax();l.append('%.3f/d %.2f%%'%(G[j],100*a[j]));X=np.c_[np.cos(2*np.pi*G[j]*t),np.sin(2*np.pi*G[j]*t)];y-=X@np.linalg.lstsq(X,y,rcond=None)[0]
        print('sector',s,'points',len(t),'%.1f-%.1f'%(t[0],t[-1]),'scatter %.4f'%r.std(),'|',' '.join(l))
    t=np.concatenate([a[1] for a in A]);r=np.concatenate([a[2] for a in A]);print('all: waves at k times the orbit 0.16654/d:')
    X=np.concatenate([f(2*np.pi*k*(t-T0)/P)[:,None] for k in range(1,7) for f in(np.cos,np.sin)],1);c=np.linalg.lstsq(X,r,rcond=None)[0]
    for k in range(6):
        h=[];
        for s,a,b in A:x=X[(t>=a[0])&(t<=a[-1])];h.append(np.linalg.lstsq(x,b,rcond=None)[0][2*k:2*k+2])
        h=np.array(h);print('k=%d all %.3f%% phase %.0f | sectors'%(k+1,100*np.hypot(*c[2*k:2*k+2]),np.degrees(np.arctan2(c[2*k+1],c[2*k]))),' '.join('%.2f@%.0f'%(100*np.hypot(*v),np.degrees(np.arctan2(v[1],v[0]))) for v in h))
    import pickle;pickle.dump(A,open('tess.pkl','wb'))
