"""Cepheus star: the orbit from the speeds alone and the eclipse dates it implies; harmonics of the clock; Aquila star: does the orbit beat a constant speed, and would random clocks do as well?"""
import numpy as np
from duo import *
def rvfit(s,P,T,j=None,free=True,e0=None,S=None,V=None):
    V=s.V if V is None else V;S=s.S if S is None else S;b=None
    for w in(0,2,4):
        x=[P,T,.05*np.cos(w),.05*np.sin(w),28,np.median(V)];f=lambda q:(s.speed(np.r_[q],s.T)-V)/S if np.hypot(q[2],q[3])<.9 else np.full(len(V),50.);r=least_squares(f,x,bounds=([P-6,T-60,-.9,-.9,0,-150],[P+6,T+60,.9,.9,100,150]),x_scale=[.2,2,.05,.05,2,1],max_nfev=100);b=r if b is None or r.cost<b.cost else b
    return b
if __name__=='__main__':
    s=mk('cep');r=rvfit(s,210.6,1441.);q=r.x;R=np.random.default_rng(1);v0=s.speed(q,s.T);X=np.array([rvfit(s,q[0],q[1],V=v0+R.normal(0,s.S)).x for i in range(60)]);e=np.hypot(X[:,2],X[:,3]);print('Cepheus, speeds alone: P %.2f +- %.2f, giant in front at %.1f +- %.1f, e %.3f (redraws up to %.3f), K %.2f +- %.2f, misfit %.1f of %d'%(q[0],X[:,0].std(),q[1],X[:,1].std(),np.hypot(q[2],q[3]),np.percentile(e,95),q[4],X[:,4].std(),2*r.cost,len(s.T)))
    k=abs(s.speed(q,s.T)-s.V)/s.S;print('   worst readings',[(round(float(s.T[i]),1),round(float(s.V[i]),1),round(float(k[i]),1)) for i in np.argsort(-k)[:3]])
    a=mk('aql');b=np.genfromtxt('c_aql.csv',delimiter=',');b=b[b[:,1]==1][0][2:];print('Aquila speeds',[(round(float(t)),round(float(v),1),round(float(x),1),round(float(m),1)) for t,v,x,m in zip(a.T,a.V,a.S,a.speed(b,a.T))])
    def lin(ph):
        u=a.speed(np.r_[b[:4],1.,0.],a.T+ph);A=np.column_stack([u,np.ones(len(u))])/a.S[:,None];c=np.linalg.lstsq(A,a.V/a.S,rcond=None)[0];return ((a.V/a.S-A@c)**2).sum(),c[0],np.linalg.inv(A.T@A)[0,0]**.5
    c0=(((a.V-np.average(a.V,weights=a.S**-2))/a.S)**2).sum();z=np.array([lin(p)[:2] for p in np.arange(0,730,5)]);l=lin(0);print('   constant speed %.1f, orbit shape from light %.1f with swing %.1f +- %.1f; shifted clocks as good with a positive swing: %d of %d'%(c0,l[0],l[1],l[2],((z[:,0]<=l[0])&(z[:,1]>0)).sum(),len(z)))
    for p in(391,401,412,422,433):r=lin(p);print('   Aquila speeds with the orbit shifted by %d d: misfit %.1f, swing %.1f +- %.1f'%(p,r[0],r[1],r[2]))
