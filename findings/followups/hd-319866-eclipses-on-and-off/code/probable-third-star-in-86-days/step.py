"""Clock control: does the wander of HD 319866 (second eclipses) show in other eclipsing stars of the same sectors? w = 1 would be the same wander."""
import pickle,glob,numpy as np
from ltt import S,J,t,y
for s in(12,66,91):
    m=(S==s)&(J==1);i=np.argsort(t[m]);a,b=t[m][i],y[m][i];o=[]
    for f in sorted(glob.glob(f'd/c_*_{s}.pkl')):
        q=pickle.load(open(f,'rb'));x,z=q[2],q[3]
        if len(x)<5 or z.std()>1.5:continue
        h=np.interp(x,a,b);h=h-h.mean();w=(h@(z-z.mean()))/(h@h);o.append((w,(z-z.mean()-w*h).std()))
    o=np.array(o);print('sector %d: wander of HD 319866 %.2f min from lowest to highest; same wander in %d other stars:'%(s,np.ptp(b),len(o)),' '.join('%+.2f'%v for v in o[:,0]),'| mean %+.2f +- %.2f'%(o[:,0].mean(),o[:,0].std(ddof=1)/len(o)**.5))
