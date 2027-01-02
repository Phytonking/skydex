"""Gaia's position readings against the orbit from speeds and light: only the size and the direction on the sky are free. The size gives the mass ratio."""
import numpy as np
from ap import load,base,fit
from joint import nu
D=load('s');t=(D[:,0]+7.5)*365.25-1802.5;X0=base(D);PO=np.genfromtxt('d/post.csv',delimiter=',')
def xy(q,t):P,tp,ec,es=q[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);v,r=nu(t,P,tp,e);return r*np.cos(v+w)
def size(q,t,y):
    x=xy(q,t);X=np.column_stack([X0,np.sin(D[:,1])*x,np.cos(D[:,1])*x]);p,C,r,n=fit(X,y,D[:,4],.01);return p,C,r,n
def chi(r,n):return ((r/np.hypot(D[:,4],n))**2)
q=np.genfromtxt('c_best.csv',delimiter=',');p,C,r,n=size(q,t,D[:,3]);p0,C0,r0,n0=fit(X0,D[:,3],D[:,4],.01);f=lambda r:np.minimum((r/np.hypot(D[:,4],n))**2,25).sum()
a0=np.hypot(p[5],p[6]);u=np.array([p[5],p[6]])/a0;ea=(u@C[5:,5:]@u)**.5
print('passes %d; extra scatter %.3f mas with the orbit, %.3f without; misfit %.1f against %.1f'%(len(D),n,n0,f(r),f(r0)))
print('parallax %.4f +- %.4f mas; size of the light path %.3f +- %.3f mas, direction %.0f deg'%(p[2],C[2,2]**.5,a0,ea,np.degrees(np.arctan2(p[5],p[6]))%180))
z=[]
for s in np.arange(30,484,6):pp,_,rr,_=size(q,t+s,D[:,3]);z.append(f(rr))
print('same orbit at %d wrong dates: misfit %.1f to %.1f'%(len(z),min(z),max(z)))
R=np.random.default_rng(4);o=[]
for k in range(600):
    qq=PO[R.integers(len(PO))];pp=size(qq,t,D[:,3])[0] if k<600 else 0;e=np.hypot(*qq[2:4]);a1=qq[4]*qq[0]*86400*np.sqrt(1-e*e)/2/np.pi/1.495978707e8
    d=R.multivariate_normal(np.zeros(7),C);ph=np.hypot(pp[5]+d[5],pp[6]+d[6]);pl=pp[2]+d[2]+.03+R.normal(0,.01);S=ph/pl/a1;rq=(1-S)/qq[9]-1;f_=1.0361e-7*qq[4]**3*qq[0]*(1-e*e)**1.5
    if rq<=0.2:o.append([a1,ph/pl,S,np.nan]+[np.nan]*6);continue
    Q=1/rq;m1=f_*(1+Q)**2/Q**3;a=(m1*(1+Q)*(qq[0]/365.25)**2)**(1/3)*215.03;o.append([a1,ph/pl,S,Q,m1,Q*m1,qq[6]*a,qq[7]*a,1/pl,a1/Q])
o=np.array(o);print('usable draws %d of %d'%(np.isfinite(o[:,3]).sum(),len(o)))
for n_,c in zip(('giant path, AU','light path, AU','ratio','partner/giant mass','giant mass','partner mass','giant radius','partner radius','distance kpc','partner path AU'),o.T):print('%s %.3f (%.3f to %.3f)'%(n_,*np.nanpercentile(c,[50,16,84])))
