"""The close orbit without trusting an optimiser: star size scanned for every tilt and size ratio (phase zero of each sector from the best fit). Covers the other reading: a companion as large as the eclipsed star or larger, and a third star giving most of the light."""
from close import *
from scipy.optimize import minimize_scalar
Z=None
def chi(r1,k,i):r=res(np.r_[r1,k,Z],i);return r@r
def two(a):
    global Z
    i,k,z=a;Z=np.array(z);g=np.arange(.03,.36,.008);c=np.array([chi(r,k,i) for r in g]);j=c.argmin();m=minimize_scalar(lambda r:chi(r,k,i),bounds=(max(.02,g[j]-.008),g[j]+.008),method='bounded',options=dict(xatol=1e-4));return i,k,min(m.fun,c[j]),m.x if m.fun<c[j] else g[j]
if __name__=='__main__':
    o=None
    r=least_squares(res,[.2,.5]+[0.]*len(D),args=(85,),x_scale=[.02,.05]+[.1]*len(D),diff_step=1e-3);z=tuple(r.x[2:]);print('zero points, percent of a turn',np.round(z,3),'size %.3f ratio %.2f chi2 %.0f'%(*r.x[:2],2*r.cost))
    KS=(.3,.35,.4,.45,.5,.55,.6,.7,.8,.9,1.,1.1,1.25,1.4,1.7,2.);IS=(90,88,86,85,84,83,82,81,80,79,78,76,74,72,70,67)
    with Pool(8) as p:R=np.array(p.map(two,[(i,k,z) for k in KS for i in IS],1))
    b=R[:,2].min();sc=b/(sum(len(d[1]) for d in D)-32);M=((R[:,2]-b)/sc).reshape(len(KS),len(IS));S=R[:,3].reshape(M.shape);print('best chi2 %.0f'%b,'\nratio  tilt',IS)
    for k,m in zip(KS,M):print('%.2f '%k,m.round(0).astype(int))
    print('best over size ratio, by tilt:',[(i,round(x,1),KS[j],round(S[j,n],3)) for n,(i,x,j) in enumerate(zip(IS,M.min(0),M.argmin(0)))]);q=np.array(KS)>=.9;print('companion as large as 0.9 or more:',[(i,round(x,1),KS[9+j] ) for i,x,j in zip(IS,M[q].min(0),M[q].argmin(0))])
