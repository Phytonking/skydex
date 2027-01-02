"""Chart data: how well each swing of the pair fits, for the real spectra and for made-up ones with a pair at rest."""
import csv,sims
from sims import *
K=np.arange(-42,67,6.)
def prof(seed):
    if seed>=0:sims.sim((seed,48,0,'F5',.06))          # leaves the made-up data in the table
    z=np.array([best(sims.T,lambda s,q:f3(s,[q[0],k,q[1],q[2]]),[48,0,0],[6,3,3])[0] for k in K]);return z-z[K==0]
if __name__=='__main__':
    sims.setup()
    with Pool(6) as p:R=p.map(prof,[-1]+list(range(100,111)),1)
    for f,y in(('c_real.csv',R[0]),('c_rest.csv',np.median(R[1:],0))):w=csv.writer(open(f,'w',newline=''));w.writerow(['swing','gain']);w.writerows([[k,round(float(v),1)] for k,v in zip(K,y)]);print(f,list(zip(K,y.round(0))))
