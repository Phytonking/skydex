"""Blind search: every period from 20 to 300 d and every start, waves taken out without leaving the dips aside. Is 94.18 d the strongest?"""
import numpy as np,lc;from lc import *;from multiprocessing import Pool
def one(a):
    t,r,pers,sgn=a;g=np.arange(t[0],t[-1],.1);c=np.round((g-g[0])/.1).astype(int);ct=np.cumsum(np.r_[0,r]);
    def box(x,w):i,j=np.searchsorted(t,x-w/2),np.searchsorted(t,x+w/2);return ct[j]-ct[i],j-i
    s1,n1=box(g,.26);s2,n2=box(g,1.1);s0,n0=box(g,.36);o,no=s2-s0,n2-n0;ok=(n1>8)&(no>20);d=np.where(ok,-(s1/np.maximum(n1,1)-o/np.maximum(no,1)),np.nan)*sgn;sg=1.48*np.nanmedian(abs(d-np.nanmedian(d)));out=[]
    for p in pers:
        b=np.round(((g-g[0])%p)/.1).astype(int);w=np.isfinite(d);S=np.bincount(b[w],d[w]);N=np.bincount(b[w]);z=np.where(N>=3,S/np.sqrt(np.maximum(N,1))/sg,0);i=z.argmax();out.append((z[i],p,g[0]+i*.1,N[i]))
    return max(out),sorted(out)[-40:]
if __name__=='__main__':
    t,y,q=load();fr,a,_,r=waves(t,y,40);print('scatter %.0f'%r.std());pers=[20.]
    while pers[-1]<300:pers.append(pers[-1]*(1+6e-5))
    pers=np.array(pers);print(len(pers),'periods');
    for nm,sg in(('dips',1),('brightenings',-1)):
        with Pool(9) as p:R=p.map(one,[(t,r,x,sg) for x in np.array_split(pers,36)])
        al=sorted([x for z in R for x in z[1]],reverse=True);keep=[]
        for x in al:
            if all(abs(x[1]/k[1]-1)>.004 for k in keep):keep.append(x)
        print(nm,[('%.1f'%x[0],'%.2f d'%x[1],'start %.1f'%x[2],int(x[3])) for x in keep[:6]])
