"""Long eclipse of sector 12: median image of the rest of the sector taken off, then a plane fitted to the pixels far from the star; three ways of taking the sky"""
import numpy as np,glob
from astropy.io import fits
from astropy.wcs import WCS
h=fits.open(glob.glob('d/tc_a_12/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);F=np.array(d['FLUX'],float);k=np.isfinite(t)&(np.array(d['QUALITY'])==0);t,F=t[k],F[k];x0,y0=WCS(h[2].header).all_world2pix(231.794880,-47.588349,0)
B=3094.7385-44*33.0528;yy,xx=np.mgrid[:13,:13];r=np.hypot(xx-x0,yy-y0);ap=(abs(xx-round(float(x0)))<=1)&(abs(yy-round(float(y0)))<=1)
w=np.abs(t-B)<1.8; j=(np.abs(t-B)>.55)&(np.abs(t-B)<4.5); print("reference frames",j.sum()); ref=np.median(F[j],0); o={}
for name,far in (('median of ring 2.5-5',(r>2.5)&(r<5)),('plane 2.5-5',(r>2.5)&(r<5)),('plane all',(r>2.5))):
    y=[]
    for im in F[w]:
        D=im-ref
        if name[0]=='m': s=9*np.median(D[far])
        else:
            X=np.c_[np.ones(far.sum()),(xx-x0)[far],(yy-y0)[far]]; q=D[far]; W=np.ones(len(q))
            for _ in range(6): b=np.linalg.lstsq(X*W[:,None],q*W,rcond=None)[0]; e=q-X@b; W=1/(1+(e/(3*np.median(abs(e))+1e-9))**2)
            s=(np.c_[np.ones(9),(xx-x0)[ap],(yy-y0)[ap]]@b).sum()
        y.append(D[ap].sum()-s)
    o[name]=np.array(y); print(name,' '.join('%.1f:%.0f'%((a-B)*24,v) for a,v in zip(t[w],y) if True))
T=t[w]; y=np.median(list(o.values()),0); e=np.std(list(o.values()),0); np.savez('d/s12.npz',t=T,y=y,e=e)
