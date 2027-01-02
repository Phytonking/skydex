"""TIC 453098720: does the spot wave drift round the orbit once in 487 days, as the finding says? Phase of the wave per sector, against the orbit."""
import numpy as np
from lc import cat
P,T=3.3798141,3838.00772;R=[]
for s,t,f in cat('c'):
    if s in(34,64):continue  # spoiled sectors
    x=((t-T)/P+.25)%1-.25;k=(abs(x)>.03)&(abs(x-.5)>.03);t,f,x=t[k],f[k],x[k]
    for a,b in((t[0],(t[0]+t[-1])/2),((t[0]+t[-1])/2,t[-1]+1)):
        m=(t>=a)&(t<b);u=t[m]-t[m].mean();A=np.c_[np.ones(m.sum()),u,np.cos(2*np.pi*x[m]),np.sin(2*np.pi*x[m])]
        if m.sum()<100 or np.ptp(t[m])<6:continue
        y=f[m]/np.median(f[m]);g=np.ones(m.sum(),bool)
        for _ in range(3):q=np.linalg.lstsq(A[g],y[g],rcond=None)[0];r=y-A@q;g=abs(r)<4*1.48*np.median(abs(r))
        R.append((s,t[m].mean(),np.hypot(q[2],q[3]),np.arctan2(q[3],q[2])/2/np.pi%1))
R=np.array(R);z=np.exp(2j*np.pi*R[:,3]);fr=np.arange(-1/60,1/60,1/20000)
def pw(z,t,fr):return abs(np.exp(-2j*np.pi*np.outer(fr,t))@z)/len(t)
for lab,a,b in(('all sectors',0,9999),('sectors 87-96, as in the finding',3600,3935),('sectors 1-13',1300,1700),('sectors 27-39',2000,2400),('sectors 61-69',2950,3250)):
    k=(R[:,1]>a)&(R[:,1]<b);p=pw(z[k],R[k,1],fr);i=p.argmax();rg=np.random.default_rng(1);N=[pw(rg.permutation(z[k]),R[k,1],fr).max() for _ in range(300)];q487=max(pw(z[k],R[k,1],np.array([1/487.,-1/487.])));print('%s: %d half sectors, best drift once in %.0f days (agreement %.2f; shuffled phases reach it in %.1f%%), at 487 days %.2f'%(lab,k.sum(),1/fr[i] if fr[i] else 1e9,p[i],100*np.mean(np.array(N)>=p[i]),q487))
print('brightest turn and half swing (%):',' '.join('%d:%.2f/%.1f'%(r[0],r[3],100*r[2]) for r in R))
