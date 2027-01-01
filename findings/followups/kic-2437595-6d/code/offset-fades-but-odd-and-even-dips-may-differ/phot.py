"""Light of every star in the six exposures. Aperture = circle plus a strip along the columns for spilled charge, soft edge. Cosmic rays found by comparing with the other exposures."""
import numpy as np,sys;from scipy.ndimage import shift as sh,median_filter
from multiprocessing import Pool
z=np.load('d/stamps.npz');S,XY,G=z['S'],z['xy'],z['G'];H=30;yy,xx=np.mgrid[-H:H+1,-H:H+1];T=np.array([1200.]*2+[1264.]*4)
AP=[(4,8),(6,12),(8,14),(12,18)]         # radius, half length of the strip
def soft(d,r):return np.clip(r+.5-d,0,1)
def one(i):
    s=S[i]/T[:,None,None];f=XY[i]-np.round(XY[i]);r0=np.hypot(xx,yy);bg=np.array([np.median(a[(r0>20)]) for a in s]);s=s-bg[:,None,None];c=s.copy();n=np.zeros(6,int)
    for it in range(2):
        al=np.array([[sh(c[k],(f[j,1]-f[k,1],f[j,0]-f[k,0]),order=1,mode='nearest') if k!=j else np.full_like(c[k],np.nan) for k in range(6)] for j in range(6)])      # others moved on j
        m=np.nanmedian(al,1);sp=1.48*np.nanmedian(abs(al-m[:,None]),1);bad=(s-m>np.maximum(6*np.sqrt(np.maximum(m,0)*T[:,None,None]+40*40*.5+400)/T[:,None,None],np.maximum(.35*abs(m),4*sp)))&(s<25000/T[:,None,None])
        c=np.where(bad,m,s);n=bad.sum((1,2))
    o=[]
    for r,l in AP:
        q=[]
        for k in range(6):
            dx,dy=xx-f[k,0],yy-f[k,1];w=np.maximum(soft(np.hypot(dx,dy),r),soft(abs(dx),2.5)*soft(abs(dy),l));q.append((w*c[k]).sum())
        o.append(q)
    return o,(c>60).any(),n
if __name__=='__main__':
    with Pool(9) as p:R=p.map(one,range(len(S)),chunksize=20)
    np.savez('d/phot.npz',F=np.array([r[0] for r in R]),n=np.array([r[2] for r in R]))
