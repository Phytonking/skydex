"""Speed of the whole pair on the 566-day orbit of Gaia DR4, from both stars' lines. w = swing seen / swing listed: +1 = near and far side as listed, -1 = swapped, 0 = no swing."""
import sys,csv
from cool import *
import cool
from scipy.optimize import minimize
PW,EW,WW,IW,TPW,AW=565.965,.2414,np.radians(320.43),np.radians(102.218),-208.825+936.875,.34158/.60071
def kepv(tt,P_=PW,Tp=TPW,e=EW,w=WW):
    M=2*np.pi*(((tt-Tp)/P_+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(nu+w)+e*np.cos(w)
KW=2*np.pi*AW*149597870.7*np.sin(IW)/(PW*86400*np.sqrt(1-EW**2))
def light():
    """brightness in RP against phase (1 = outside eclipse), from Gaia"""
    x=[(((float(r['rp_obs_time'])-1802.5-T0)/P)%1,float(r['rp_flux'])) for r in csv.DictReader(open('d/phot.csv')) if r['rp_flux']];x=np.array(sorted(x));m=np.median(x[(x[:,0]>.1)&(x[:,0]<.4),1]);return x[:,0],np.minimum(x[:,1]/m,1.02)
PH,FL=light()
def lightat(ph):
    """shape of the main eclipse by phase distance, both sides folded"""
    d=np.minimum(PH,1-PH);o=np.argsort(d);a=np.minimum(ph,1-ph);return np.interp(a,d[o],FL[o])
SH=.11
class M2(Model):
    def __init__(s,t,D,K1,dv,sh=SH,sm=3e5,ridge=3.,wt=None):
        s.t,s.D=t,D;ph=((t-T0)/P)%1;s.sn=np.sin(2*np.pi*(t-T0)/P);F=lightat(ph);sec=abs(ph-.5)<.09;s.cs=np.where(sec,np.maximum(sh-(1-F),.01)/F,sh/F)/sh;s.hs=(1-s.cs*sh)/(1-sh);M=REG*sm+np.eye(NG)*ridge;s.b=np.zeros(NG);s.yy=0;s.X=[];s.wt=np.ones(len(t)) if wt is None else wt
        for j,(lw,W,Q,q) in enumerate(D):
            k=np.arange(len(lw));i,f=rows(lw,dv[j]-K1*s.sn[j]);h=s.hs[j];X=csr_matrix((np.r_[(1-f)*W,f*W]*h,(np.r_[k,k],np.r_[i,i+1])),shape=(len(lw),NG));U=X.T@Q;G=(X.T@X).tocoo();M[G.row,G.col]+=G.data*s.wt[j];M-=s.wt[j]*U@U.T;s.b+=s.wt[j]*(X.T@q);s.yy+=s.wt[j]*(q@q);s.X.append(X)
        s.L=cho_factor(M);s.z=cho_solve(s.L,s.b);s.c0=s.yy-s.b@s.z;s.n=sum(len(d[0])*w for d,w in zip(D,s.wt))
    def total(s,T,v):
        A=y=0.;r=np.zeros(NG)
        for j,(lw,W,Q,q) in enumerate(s.D):
            if s.wt[j]==0:continue
            U=np.interp(lw-v[j]/C,*T)*W*s.cs[j];U=U-Q@(Q.T@U);A+=s.wt[j]*(U@U);y+=s.wt[j]*(U@q);r+=s.wt[j]*(s.X[j].T@U)
        f=cho_solve(s.L,r);A-=r@f;y-=s.b@f;return s.c0-y*y/A,y/A
def chi(p,t,D,T,W,wt=None,full=False):
    K1,K2,g,w=p;dv=w*W;m=M2(t,D,K1,dv,wt=wt);c,a=m.total(T,g+dv+K2*m.sn);return (c,a,m.n) if full else c
def fit(t,D,T,W,wt=None,free=True,x0=(45,215,-45,0.)):
    x0=list(x0);f=(lambda p:chi(p,t,D,T,W,wt)) if free else (lambda p:chi((*p,0.),t,D,T,W,wt));n=4 if free else 3;S=np.array([x0[:n]]+[[x0[i]+(d if i==j else 0) for i in range(n)] for j,d in enumerate((12,8,8,6.)[:n])]);r=minimize(f,x0[:n],method='Nelder-Mead',options=dict(initial_simplex=S,xatol=.1,fatol=.05,maxiter=220));return r.x,r.fun
def get(keep='all'):
    if keep=='all':return data(lambda ph:np.arange(len(ph)))
    return data()
if __name__=='__main__':
    print('swing of the pair if as listed: %.1f km/s'%KW);print('light in RP at phases 0 .02 .05 .08 .12',lightat(np.array([0,.02,.05,.08,.12])).round(2))
    def job(a):
        k,n,b=a;t,D=get(k);T=tpl(n,b);W=KW*kepv(t);x,c=fit(t,D,T,W);x0,c0=fit(t,D,T,W,free=False);_,s,N=chi(x,t,D,T,W,full=True);sc=c/N;cm=chi((*x0,-1.),t,D,T,W);cp=chi((*x0,1.),t,D,T,W);return a,len(t),x,c0,c,sc,s,cp,cm
    with Pool(8) as p:
        for a,n,x,c0,c,sc,s,cp,cm in p.imap(job,[(k,n,b) for k in('all','out') for n,b in(('F2',55),('F5',55),('A9',55),('F9',55))],1):print(a,n,'spectra | K1 %.0f K2 %.0f mean %.0f w %+.2f share %.3f'%(*x,s),'| gain of the swing %.1f | w=+1: %.1f, w=-1: %.1f against none'%((c0-c)/sc,(cp-c0)/sc,(cm-c0)/sc),'scale %.3f'%sc,flush=True)
