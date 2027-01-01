"""Strength of the five-line water pattern against sky speed, in every ring, and the best speed."""
import os;from spin import *
p=pattern(12.,.75);p=p/p[2];out=[]
for o,nm in(('001','Ceres'),('005','Pallas'),('006','Hygiea')):
    N=[n for n in(1,2,3) if os.path.exists(f'd/ring_{o}_{n}.npz')]
    if not N:continue
    vs=np.arange(-1200,1201,10.);y=[]
    for v in vs:
        L=[l*(1+(V[o]+v)/C) for l in WET];a=np.mean([[fit(*[q if i<2 else q[r] for i,q in enumerate(load(o,n))],L)[0] for n in N] for r in range(1,4)],(0,1));y.append((a*p[:5]).sum()/(p[:5]**2).sum())
    y=np.array(y);i=abs(vs).argsort()[:1];far=abs(vs)>300;k=abs(vs-vs[np.argmax(np.where(abs(vs)<100,y,-9))])<=30;c=np.polyfit(vs[k],y[k],2);print(nm,'strength at own speed %.1f, scatter elsewhere %.2f, highest elsewhere %.1f, peak at %+.0f km/s'%(y[i][0],y[far].std(),y[far].max(),-c[1]/2/c[0]));out.append(y)
np.savetxt('speed.csv',np.c_[vs,np.array(out).T],fmt='%.2f',delimiter=',',header='speed from own speed km/s,Ceres,Pallas,Hygiea'[:None],comments='')
