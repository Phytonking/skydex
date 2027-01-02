"""Map of the misfit over both swings, orbit held at the entry's. Own free spectrum for each star, or one shared spectrum with the best light ratio."""
from dk import *
t,D=load();S=shape(t,ECC*np.cos(WY),ECC*np.sin(WY));KA=np.arange(70,211,20.);KB=np.arange(70,211,20.)
def job(a):
    m,i,j=a
    if m=='free':return a,chi(t,D,i*S,-j*S),0
    R=[(chi(t,D,i*S,-j*S,'same',r),r) for r in(.25,.4,.63,1,1.6,2.5,4.)];return (a,)+min(R)
if __name__=='__main__':
    J=[(m,i,j) for m in('free','same') for i in KA for j in KB]
    with Pool(9) as p:R=p.map(job,J,2)
    for m in('free','same'):
        Z=np.array([r[1] for r in R if r[0][0]==m]).reshape(len(KA),-1);Q=np.array([r[2] for r in R if r[0][0]==m]).reshape(len(KA),-1);print(m,'best',Z.min().round(1));print('KA \\ KB',KB)
        for i,z,q in zip(KA,Z-Z.min(),Q):print(i,z.round(0),q if m=='same' else '')
