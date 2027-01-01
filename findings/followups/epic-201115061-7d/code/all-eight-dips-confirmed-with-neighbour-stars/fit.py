"""Joint fit: trend + pointing + shared changes + dip. Everything linear, so a planted dip comes back at full size by construction."""
from lib import *
B=dict(np.load('d/base.npz'))   # read at once: shared open files break in parallel runs
class Star:
    """one star, one pixel file; own=False uses only neighbour information"""
    def __init__(s,n,c,r=3.,npc=3,step=1.,which=None,deg=3):
        k=load(n,c); cad=B[f'{c}_cad']; i=np.clip(np.searchsorted(k['cad'],cad),0,len(k['cad'])-1); ok=k['cad'][i]==cad; f=flux(k,r)[i]; t=B[f'{c}_t']; g=ok&B[f'{c}_good']&np.isfinite(f)&(f>.3); px=B[f'{c}_px']; PC=B[f'{c}_PC']; s.seg=[]
        for m,w in enumerate(parts(t)):
            if w.sum()<50 or (which is not None and m not in which): continue
            # the roll sets the pointing error; its shape changes slowly, so the main part is cut into pieces of about 12 days for the pointing terms only
            q=w&g; tt=t[q]; n=max(1,int(round(np.ptp(tt)/12))); e=np.linspace(tt[0],tt[-1]+1e-6,n+1); cols=[trend(tt,step)]
            x,y=px[q,0],px[q,1]
            for a in range(n):
                z=(tt>=e[a])&(tt<e[a+1]); u,v=[(h-h[z].mean())/h[z].std() for h in (x,y)]; T=[u**p for p in range(1,deg+1)]+[v,v*v,u*v]; T=np.clip(np.stack(T,1),-30,30)*z[:,None]; cols.append(T-z[:,None]*T[z].mean(0)); cols.append(z[:,None]*1.) if a else None
            cols.append(PC[q][:,:npc]); A=np.concatenate(cols,1); s.seg.append([tt,f[q]/np.median(f[q]),A,np.ones(q.sum(),bool)])
        s.clean()
    def clean(s,k=5,keep=None):
        """throw out wild points: bright ones from 4.5 sigma, faint ones only when a single exposure stands out by itself (so never a dip of hours)"""
        s.Q=[]; s.sig=[]
        for g in s.seg:
            t,f,A,ok=g
            for _ in range(5):
                c=np.linalg.lstsq(A[ok],f[ok],rcond=None)[0]; r=f-A@c; sg=1.4826*np.median(abs(r[ok]-np.median(r[ok]))); nb=np.minimum(np.r_[0,r[:-1]],np.r_[r[1:],0]); lone=(r<-6*sg)&(np.maximum(np.r_[0,r[:-1]],np.r_[r[1:],0])>-2*sg); ok=(r<4.5*sg)&~lone
            g[3]=ok; U,S,_=np.linalg.svd(A[ok],full_matrices=False); s.Q.append(U[:,S>S[0]*1e-9]); s.sig.append(np.std(r[ok])*np.sqrt(ok.sum()/max(ok.sum()-len(c),1)))
    def depth(s,tc,dur=DUR,per=False):
        """depth (ppm) and plain error for dips at the times tc (one common depth, or each alone)"""
        out=[]
        for (t,f,A,ok),Q,sg in zip(s.seg,s.Q,s.sig):
            T=[x for x in np.atleast_1d(tc) if t[0]-.02<x<t[-1]+.02 and (abs(t[ok]-x)<dur/2).sum()>=3]
            if not T: continue
            if per:
                D=np.stack([dip(t[ok],x,dur) for x in T],1); D=D-Q@(Q.T@D); y=f[ok]-Q@(Q.T@f[ok]); M=np.linalg.inv(D.T@D); out+= list(zip(T,M@(D.T@y)*1e6,np.sqrt(np.diag(M))*sg*1e6))
            else:
                d=sum(dip(t[ok],x,dur) for x in T); d=d-Q@(Q.T@d); y=f[ok]; out.append((d@y/sg**2,d@d/sg**2))
        if per: return out
        if not out: return np.nan,np.nan
        a=np.array(out).sum(0); return a[0]/a[1]*1e6,1e6/np.sqrt(a[1])
    def clean_light(s):
        """light with pointing and trend off, dips kept (fit made with the dips in the model)"""
        o=[]
        for (t,f,A,ok) in s.seg:
            D=sum(dip(t,T0+P*k) for k in range(-9,8))[:,None]; X=np.c_[A,D]; c=np.linalg.lstsq(X[ok],f[ok],rcond=None)[0]; o.append(np.c_[t,f-A@c[:-1]][ok])
        return np.concatenate(o)
EPH=T0+P*np.arange(-9,8)
