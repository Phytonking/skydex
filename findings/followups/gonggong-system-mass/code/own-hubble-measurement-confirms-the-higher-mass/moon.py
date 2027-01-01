"""Joint fit of one visit: Gonggong (centre, light, sky plane per frame; shape per filter) + moon (one place, one light ratio per filter)."""
from lib import *
import pickle
E1=0.05
def sh2(C,a,b): return np.roll(np.roll(C,a,0),b,1)
def deriv(C):
    """second derivatives of a star image (knots are 0.5 pix apart): widening in x, in y, and along the diagonal"""
    return [(sh2(C,0,1)+sh2(C,0,-1)-2*C)/H**2,(sh2(C,1,0)+sh2(C,-1,0)-2*C)/H**2,(sh2(C,1,1)+sh2(C,-1,-1)-sh2(C,1,-1)-sh2(C,-1,1))/4/H**2]
def shape(C,dx,dy,sh,B=()):
    """star image + sum of small changes (B), one amount each"""
    return ev(C+sum(x*y for x,y in zip(sh,B)),dx,dy) if np.any(sh) else ev(C,dx,dy)
class Visit:
    def __init__(s,fr,CP,BS=None,moonC=None):
        s.B={k:BS[k] if BS else deriv(CP[k]) for k in sorted({f['filt'] for f in fr})}; s.ns=len(next(iter(s.B.values())))
        s.fr=[dict(f) for f in fr]; s.fl=sorted({f['filt'] for f in fr}); s.C=CP; s.sh={k:np.zeros(s.ns) for k in s.fl}; s.q={k:0. for k in s.fl}; s.d=np.zeros(2); s.moon=False
        s.mC=moonC or CP; s.msh=False
        for f in s.fr: f['good']=np.ones_like(f['ok']);f['pl']=np.zeros(2);f['iJ']=np.linalg.inv(f['J']); f['F']=max(f['F'],5000)
    def host(s,f,c=None,sh=None):
        c=f['c'] if c is None else c
        return shape(s.C[f['filt']],f['X']-c[0],f['Y']-c[1],s.sh[f['filt']] if sh is None else sh,s.B[f['filt']])
    def sat(s,f,d=None,c=None):
        c=f['c'] if c is None else c; o=f['iJ']@(s.d if d is None else d)
        return shape(s.mC[f['filt']],f['X']-c[0]-o[0],f['Y']-c[1]-o[1],s.sh[f['filt']] if s.msh else np.zeros(1),s.B[f['filt']])
    def model(s,f): 
        return f['F']*(s.host(f)+(s.q[f['filt']]*s.sat(f) if s.moon else 0))+f['b']+f['pl'][0]*(f['X']-f['c'][0])+f['pl'][1]*(f['Y']-f['c'][1])
    def step(s):
        """one Gauss-Newton step; returns covariance of (east,north,ratios)"""
        n=len(s.fr);nf=len(s.fl);ns=s.ns; ng=(2+nf if s.moon else 0)+ns*nf; AT=np.zeros((ng+6*n,)*2);BT=np.zeros(ng+6*n); off=2+nf if s.moon else 0
        for k,f in enumerate(s.fr):
            g=f['ok']&f['good'];fl=s.fl.index(f['filt']); M=s.model(f); sg=np.sqrt(var(f,M-f['b'])); col={}
            P=s.host(f);S=s.sat(f) if s.moon else 0;q=s.q[f['filt']] if s.moon else 0
            for a in (0,1):
                e=np.zeros(2);e[a]=E1
                col[ng+6*k+a]=f['F']*(s.host(f,f['c']+e)-s.host(f,f['c']-e)+(q*(s.sat(f,c=f['c']+e)-s.sat(f,c=f['c']-e)) if s.moon else 0))/2/E1
                if s.moon: e2=e*40; col[a]=f['F']*q*(s.sat(f,s.d+e2)-s.sat(f,s.d-e2))/2/E1/40
            col[ng+6*k+2]=P+q*S;col[ng+6*k+3]=np.ones_like(P);col[ng+6*k+4]=(f['X']-f['c'][0]);col[ng+6*k+5]=(f['Y']-f['c'][1])
            if s.moon: col[2+fl]=f['F']*S
            for a in range(ns):
                col[off+ns*fl+a]=f['F']*ev(s.B[f['filt']][a],f['X']-f['c'][0],f['Y']-f['c'][1])
            I=list(col);A=np.stack([(col[i]/sg)[g] for i in I],1);y=((f['d']-M)/sg)[g]; ix=np.ix_(I,I); AT[ix]+=A.T@A; BT[I]+=A.T@y
        D=np.sqrt(np.maximum(AT.diagonal(),1e-20)); V=np.linalg.pinv(AT/np.outer(D,D),rcond=1e-10)/np.outer(D,D); x=V@BT
        if s.moon:
            o=x[:2]*min(1,40/max(np.hypot(*x[:2]),1e-9)); s.d=s.d+o
            for i,k in enumerate(s.fl): s.q[k]+=x[2+i]
        for i,k in enumerate(s.fl):
            if ns: s.sh[k]=s.sh[k]+x[off+ns*i:off+ns*i+ns]
        for k,f in enumerate(s.fr): p=x[ng+6*k:ng+6*k+6]; f['c']=f['c']+np.clip(p[:2],-.5,.5);f['F']+=p[2];f['b']+=p[3];f['pl']=f['pl']+p[4:]
        return V,np.abs(x[:2]).max() if s.moon else 0
    def clip(s,k=4.5,tol=.03):
        T=C=0
        for f in s.fr:
            M=s.model(f);sg=np.sqrt(var(f,M-f['b']));f['good']=np.abs(f['d']-M)<k*sg+tol*np.maximum(M-f['b'],0); g=f['good']&f['ok']; T+=(((f['d']-M)/sg)[g]**2).sum();C+=g.sum()
        s.chi2=T;s.n=C; return T/C
    def fit(s,d=None,n=6,clip=True):
        if d is not None: s.moon=True; s.d=np.array(d,float); s.q={k:.01 for k in s.fl}
        for it in range(n):
            V,x=s.step()
            if clip and it<n-2: s.clip([30,10,6,4.5,4.5,4.5][min(it,5)],[.5,.1,.05,.03,.03,.03][min(it,5)])
        c=s.chi2/s.n if clip else 1
        if s.moon: s.V=V[:2+len(s.fl),:2+len(s.fl)]*max(c,1)
        return s
    def search(s,step=20,rad=620,rmin=200):
        """blind map: light ratio / error at every place around Gonggong (moon not in the model)"""
        g=np.arange(-rad,rad+1,step); out=[]
        res=[((f['d']-s.model(f)),f['ok']&f['good'],1/var(f,s.model(f)-f['b'])) for f in s.fr]
        for e in g:
            for n in g:
                r=np.hypot(e,n)
                if r<rmin or r>rad: continue
                a=b=0
                for f,(y,ok,w) in zip(s.fr,res):
                    S=f['F']*s.sat(f,np.array([e,n])); a+=(S*y*w)[ok].sum();b+=(S*S*w)[ok].sum()
                out.append((e,n,a/b,a/np.sqrt(b)))
        return np.array(out)
    def resid(s): # residual images, for building and looking
        return [f['d']-s.model(f) for f in s.fr]
