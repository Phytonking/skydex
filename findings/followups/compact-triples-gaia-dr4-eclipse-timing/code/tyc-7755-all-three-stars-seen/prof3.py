"""Chart data: how well each swing of the pair fits (all else free), real spectra and made-up ones with a pair at rest; the cost of a swing of 20 km/s."""
import csv,ctrl3
from ctrl3 import *
K=np.arange(-8,41,4.)
def prof(seed):
    if seed>=0:ctrl3.sim((seed,0.,ctrl3.x0[1]))
    z=np.array([best(ctrl3.s,(104,k,137,0,-41),free=(1,0,1,1,1))[0] for k in K]);return z-z[K==0]
if __name__=='__main__':
    setup()
    with Pool(5) as p:R=p.map(prof,[-1]+list(range(200,214)),1)
    for f,y in(('c_real.csv',R[0]),('c_rest.csv',np.median(R[1:],0))):w=csv.writer(open(f,'w',newline=''));w.writerow(['swing','gain']);w.writerows([[k,round(float(v),1)] for k,v in zip(K,y)]);print(f,' '.join('%d:%.1f'%v for v in zip(K,y)))
    g=ctrl3.g0=best(ctrl3.s,X0)[0]
    for k in(17.5,20,22.5):print('swing of the pair held at %.1f: worse by %.1f'%(k,g-best(ctrl3.s,(104,k,137,0,-41),free=(1,0,1,1,1))[0]))
