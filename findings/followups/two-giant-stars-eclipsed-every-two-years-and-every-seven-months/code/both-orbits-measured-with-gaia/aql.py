"""Aquila star: every main eclipse, and every date of the claimed second eclipse, in each survey against the 40-120 days around it."""
import numpy as np,pandas as pd
from lc2 import load
d=load('aql');P=730.2
def near(T,h,lab):
    for k in range(-2,6):
        c=T+k*P;o=[]
        for s,g in d.groupby('s'):
            b=g[(abs(g.t-c)>25)&(abs(g.t-c)<110)];i=g[abs(g.t-c)<h]
            if len(b)<4 or len(i)==0:continue
            m=b.m.median();sc=max(1.48*np.median(abs(b.m-m)),.004);n=i.groupby(np.floor(i.t)).agg(t=('t','mean'),m=('m','median'),c=('m','size'));sg=sc/np.sqrt(len(i));o.append('%s %+.3f+-%.3f (%d nights)'%(s,(i.m-m).median(),1.25*sg,len(n)))
        if o:print(lab,'BTJD %.0f'%c,'|',' '.join(o))
near(1344.5,9,'main');print()
near(1622,3.5,'second');print()
for c in(1622,2352.2,3082.4,3812.6,891.8,161.6):
    print('around %.0f:'%c)
    for s in('Zg','Zr','Zi','Ag','AV','GG','GB'):
        g=d[(d.s==s)&(abs(d.t-c)<16)];b=d[(d.s==s)&(abs(d.t-c)>16)&(abs(d.t-c)<90)].m.median()
        if len(g):n=g.groupby(np.floor(g.t)).agg(t=('t','mean'),m=('m','median'),k=('m','size'));print('  ',s,' '.join('%+.1f:%+.3f(%d)'%(a.t-c,a.m-b,a.k) for a in n.itertuples()))
# blind scan: depth in a 7-day window folded on 730.2 d at every phase
o=[]
for c in np.arange(0,730,2.):
    num=den=0;ks=set()
    for s in('Zg','Zr','Ag'):
        g=d[(d.s==s)];x=(g.t-1344.5-c+P/2)%P-P/2;k=abs(x)<3.5;q=(abs(x)>8)&(abs(x)<50)
        if k.sum()<2 or q.sum()<10:continue
        for e_ in np.unique(np.round((g.t[k]-1344.5-c)/P)):
            kk=k&(np.round((g.t-1344.5-c)/P)==e_);qq=q&(np.round((g.t-1344.5-c)/P)==e_)
            if kk.sum()<1 or qq.sum()<6:continue
            n=len(np.unique(np.floor(g.t[kk])));v=g.m[kk].median()-g.m[qq].median();sg=.015/np.sqrt(n) if s!='Ag' else .06/np.sqrt(n);num+=v/sg**2;den+=1/sg**2;ks.add(e_)
    if den:o.append((c,num/den,num/den**.5,len(ks)))
o=np.array(o);i=np.argsort(-o[:,2])[:25];print('strongest 7-day dips by days after main eclipse:',' '.join('%d:%.3f(%.1f,%d)'%tuple(o[j]) for j in sorted(i)))
