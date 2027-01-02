"""The other four binaries: eclipse times per TESS sector, same program."""
import lcs,pickle,sys,numpy as np
from multiprocessing import Pool
from stars import S
X={'dn':(333.387058,55.973591,3.306155,.09),'cw':(135.588614,-52.841355,2.360927,.10),'v1216':(253.740448,-43.940892,3.920626,.08),'as':(103.566924,-7.86426,2.448383,.105)}
SE={'dn':(16,17,56,57,76,77,83,84),'cw':(8,9,10,35,36,62,63,89,90),'v1216':(12,39,66,93,103),'as':(6,33,87,110,111)}
def w(a):
    n,r=a;S[n]=X[n];lcs.SS=SE[n];return lcs.work((n,r))
if __name__=='__main__':
    with Pool(8) as p:O=p.map(w,[(n,r) for n in X for r in(2.,3.)],1)
    pickle.dump(O,open('others.pkl','wb'))
    for n,rad,o in O:
        T0,P,E=o;print(n,'ap %.0f P %.7f T0 %.4f'%(rad,P,T0))
        for nm,R in zip(('main  ','second'),E):print('   ',nm,' | '.join('%d: %+.2f+-%.2f (%d) %.1f%%'%(s,np.mean(x),np.std(x,ddof=1)/len(x)**.5,len(x),100*np.mean([r[4] for r in R if r[0]==s])) for s in SE[n] if len(x:=np.array([r[2] for r in R if r[0]==s])*1440)>1),flush=True)
