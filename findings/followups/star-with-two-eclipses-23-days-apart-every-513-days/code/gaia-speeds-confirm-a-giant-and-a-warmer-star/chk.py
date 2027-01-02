"""Which nights fall inside an eclipse, new against the finding; errors of Gaia's light path by drawing passes again; what equal masses would give; the speed orbit tested with shuffled speeds."""
import numpy as np,pandas as pd
import posi
from posi import D,X0,t,q,xy,base
from lc import load
from joint import light,speed,T,V,S
from mc import conj
d=load();c=conj(q);P=q[0];m=light(q,d.t.to_numpy());d['m']=m;s=d[d.m<.99].copy();s['k']=np.round((s.t-c[0])/P).astype(int);s['w']=np.where(((s.t-c[0]+10)%P)<21,'first','second')
for (w,k),g in s.groupby(['w','k']):print('%s eclipse, orbit %d (BTJD %.1f):'%(w,k,c[0 if w=='first' else 1]+k*P),', '.join('%s n %d seen %.3f +- %.3f model %.3f'%(a,len(h),(h.f/h.e**2).sum()/(1/h.e**2).sum(),(1/h.e**2).sum()**-.5,h.m.mean()) for a,h in g.groupby('s')))
R=np.random.default_rng(6);z=[]
X=np.column_stack([X0,np.sin(D[:,1])*xy(q,t),np.cos(D[:,1])*xy(q,t)])
for i in range(400):j=R.integers(0,len(D),len(D));p=np.linalg.lstsq(X[j]/D[j,4:5],D[j,3]/D[j,4],rcond=None)[0];z.append(np.hypot(p[5],p[6]))
print('light path, passes drawn again: %.3f +- %.3f mas'%(np.mean(z),np.std(z)))
e=np.hypot(q[2],q[3]);a1=.843
for Q in(.8,.9,1.,1.1):print('partner/giant %.1f: expected light path %.3f mas at parallax .340, %.3f at .395'%(Q,a1*(1-.207*(1+1/Q))*.340,a1*(1-.207*(1+1/Q))*.395))
g=(T-q[1]+P/2)%P-P/2;pd.DataFrame(dict(x=g.round(2),y=V.round(1))).sort_values('x').to_csv('c_rv.csv',index=False)
u=np.unique(np.concatenate([np.arange(-250,257,10),np.arange(-40,40,1.)]));pd.DataFrame(dict(x=u,y=speed(q,q[1]+u).round(2))).to_csv('c_mod.csv',index=False)
r=(speed(q,T)-V)/np.hypot(S,2.25);print('speeds: misfit %.1f of %d'%((r*r).sum(),len(T)),'top visits',V[V>85],'eclipse middles from closest approach %.1f %.1f'%(c[0]-q[1],c[1]-q[1]))
