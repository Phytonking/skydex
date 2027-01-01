"""Blind search 3-60 days in the same light; upside down; shuffled; and for a second planet after the dips are cut out."""
import numpy as np
from multiprocessing import Pool
from lc import *
t,y,Q=load();st=1/48.;B=13.4/24
def strengths(t,y,D):   # loss at every half hour against both sides
    g=np.arange(t[0]+1.2,t[-1]-1.2,1/24.);o=np.full(len(g),np.nan);c=np.r_[0,np.cumsum(y)];c2=np.searchsorted
    def mean(a,b):i,j=c2(t,a),c2(t,b);n=j-i;return np.where(n>0,(c[j]-c[i])/np.maximum(n,1),np.nan),n
    m,n=mean(g-.42*D,g+.42*D);l,nl=mean(g-.6*D-.6,g-.6*D);r,nr=mean(g+.6*D,g+.6*D+.6);o=(l+r)/2-m;o[(n<.7*.84*D*48.9)|(nl<20)|(nr<20)]=np.nan;return g,o
def grid(a=3.,b=60.):
    o=[];P=a
    while P<b:o.append(P);P+=P*P*.5/24/1450*1.5
    return np.array(o)
PS=grid()
def search(g,o):
    k=np.isfinite(o);g,o=g[k],o[k];s=1.4826*np.median(abs(o-np.median(o)));z=np.clip((o-np.median(o))/s,-6,6);best=np.zeros((len(PS),2))
    for i,P in enumerate(PS):
        m=int(P*24/1.);j=((g%P)/P*m).astype(int);n=np.bincount(j,minlength=m);v=np.bincount(j,z,m)/np.sqrt(np.maximum(n,1));v[n<4]=0;q=v.argmax();best[i]=v[q],(q+.5)/m*P
    return best
def job(a):
    kind,seed,D=a;tt,yy=t,y
    if kind in('cut','shuf'):k=abs((t-T0+P0/2)%P0-P0/2)>.45;tt,yy=t[k],y[k]
    g,o=strengths(tt,yy,D)
    if kind=='down':o=-o
    if kind=='shuf':
        r=np.random.default_rng(seed)
        q=(g//90).astype(int)
        for u in np.unique(q):o[q==u]=np.roll(o[q==u],r.integers(1,(q==u).sum()))
    b=search(g,o);i=b[:,0].argmax();return kind,D*24,b[i,0],PS[i],b[i,1]
if __name__=='__main__':
    J=[(k,0,D/24) for D in(4,8,13.4) for k in('real','down','cut')]+[('shuf',s,D/24) for D in(4,8,13.4) for s in range(8)]
    with Pool(9) as p:R=p.map(job,J,chunksize=1)
    for r in R[:9]:print('%-5s length %.1f h: strongest %.1f at %.3f days'%r[:4])
    for D in(4,8,13.4):print('shuffled, length',D,': strongest of 8: %.1f'%max(r[2] for r in R if r[0]=='shuf' and abs(r[1]-D)<.1))
