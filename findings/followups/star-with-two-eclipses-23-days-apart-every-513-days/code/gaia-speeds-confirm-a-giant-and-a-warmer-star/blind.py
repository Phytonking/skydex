"""Orbit from the speeds alone, and where it puts the two eclipses; then the same with shuffled speeds."""
import numpy as np
from joint import *
def conj(p):
    P,tp,ec,es=p[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);o=[]
    for a in(-np.pi/2,np.pi/2):v=a-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(v/2));o.append(tp+P/2/np.pi*(E-e*np.sin(E)))
    return o
def fit(V,S,j,st):
    b=None
    for x in st:
        f=lambda p:(speed(p,T)-V)/np.hypot(S,j) if np.hypot(p[2],p[3])<.97 else np.full(len(T),99.)
        r=least_squares(f,x,bounds=([480,850,-.98,-.98,3,0],[550,1000,.98,.98,150,80]),x_scale=[1,1,.05,.05,3,2],max_nfev=200)
        if b is None or r.cost<b.cost:b=r
    return b
ST=[[P,tp,e*np.cos(w),e*np.sin(w),35,35] for P in(505,513,521) for tp in(918,924,930) for e in(.7,.87) for w in(-.5,0,.5)]
if __name__=='__main__':
    for j in np.arange(0,5,.25):
        r=fit(V,S,j,ST)
        if 2*r.cost<=len(T)-6:break
    p=r.x;rg=np.random.default_rng(1);X=[]
    for q in range(150):k=fit(speed(p,T)+rg.normal(0,np.hypot(S,j)),S,j,[p]).x;X.append([k[0],k[1],np.hypot(k[2],k[3]),np.degrees(np.arctan2(k[3],k[2])),k[4],k[5],*conj(k)])
    s=np.std(X,0);c=conj(p);print('speeds alone: extra scatter %.2f, misfit %.1f of %d'%(j,2*r.cost,len(T)))
    for n,a,b in zip(('P','peri','e','w','K','mean'),(p[0],p[1],np.hypot(p[2],p[3]),np.degrees(np.arctan2(p[3],p[2])),p[4],p[5]),s):print('  %s %.3f +- %.3f'%(n,a,b))
    print('eclipses from the speeds: first %.2f +- %.2f, second %.2f +- %.2f, gap %.2f +- %.2f (seen: see mc.txt)'%(c[0],s[6],c[1],s[7],c[1]-c[0],np.std([x[7]-x[6] for x in X])))
    c0=np.median(V);print('no orbit: misfit %.0f'%(((V-np.average(V,weights=1/(S**2+j*j)))**2/(S**2+j*j)).sum()))
