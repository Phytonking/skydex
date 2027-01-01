"""Chart: spots, zero points and the other planets taken away, both orbits folded"""
import csv,numpy as np
from gp import *
d=load(); t,v,e,I=d; X=design(t,I); L,h=best(*d,X); _,m,B=solve(*d,h,X); C=cov(t,e,I,h); r=v-X@m; N=C.copy(); i=np.diag_indices(len(t)); j=np.array([h[4+tels(I).index(M.get(q,q))] for q in I]); n2=e**2+np.exp(2*j); K=C-np.diag(n2); spot=K@np.linalg.solve(C,r)
for q,p in enumerate('bc'):
    P,t0=PL[p]; ph=((t-t0)/P+.5)%1-.5; y=v-X@m+X[:,q]*m[q]-spot; o=csv.writer(open(f'p_{p}.csv','w'),lineterminator='\n'); o.writerow(['orbit','speed_m_s'])
    for a in np.arange(-.5,.5,.1): k=(ph>=a)&(ph<a+.1); w=1/n2[k]; o.writerow(['%.3f'%np.average(ph[k],weights=w),'%.2f'%np.average(y[k],weights=w)])
    o=csv.writer(open(f'p_{p}fit.csv','w'),lineterminator='\n'); o.writerow(['orbit','speed_m_s']); [o.writerow(['%.3f'%a,'%.3f'%(-m[q]*np.sin(2*np.pi*a))]) for a in np.linspace(-.5,.5,41)]
print(open('p_b.csv').read(),open('p_c.csv').read())
