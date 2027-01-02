"""What varies besides the eclipses? Sectors 41 to 83 in 10-minute steps, eclipses left out, slow trends removed."""
import numpy as np
from multiprocessing import Pool
from lc import raw,SS,P,T0
def one(s):
    t,f,b=raw(s,2.5);f=f/np.median(f);k=(abs(((t-T0)/P+.5)%1-.5)>.03)&(abs(((t-T0)/P-.75797+.5)%1-.5)>.03)&(abs(((t-T0)/P+.1+.5)%1-.5)>.06);t,f=t[k],f[k];m=np.floor(t*144).astype(int);u,i=np.unique(m,return_inverse=True);n=np.bincount(i);x=np.bincount(i,t)/n;y=np.bincount(i,f)/n;o=[]
    for q in np.split(np.arange(len(x)),np.where(np.diff(x)>.2)[0]+1):
        if len(q)<150:continue
        v=2*(x[q]-x[q].mean())/np.ptp(x[q]);o.append((x[q],y[q]-np.polynomial.chebyshev.chebval(v,np.polynomial.chebyshev.chebfit(v,y[q],int(np.ptp(x[q])/1.5)+2))))
    T=np.concatenate([a for a,_ in o]);Y=np.concatenate([a for _,a in o]);g=abs(Y)<6*1.48*np.median(abs(Y));T,Y=T[g],Y[g];G=np.arange(.6,70,.02);L=[];sd=Y.std()
    for _ in range(6):a=abs(np.exp(-2j*np.pi*np.outer(G,T))@Y)*2/len(T);j=a.argmax();L.append('%.2f:%.3f%%'%(G[j],100*a[j]));X=np.c_[np.cos(2*np.pi*G[j]*T),np.sin(2*np.pi*G[j]*T)];Y=Y-X@np.linalg.lstsq(X,Y,rcond=None)[0]
    return 'sector %d points %d noise step to step %.5f scatter %.5f left %.5f | '%(s,len(T),np.median(abs(np.diff(Y)))*1.05,sd,Y.std())+' '.join(L)
if __name__=='__main__':
    with Pool(7) as p:print('\n'.join(p.map(one,SS[1:])))
