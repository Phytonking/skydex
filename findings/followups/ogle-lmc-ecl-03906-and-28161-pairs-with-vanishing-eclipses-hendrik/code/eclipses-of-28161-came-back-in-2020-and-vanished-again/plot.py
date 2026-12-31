"""Depth of both dips of pair 2 by year, measured at the phases of the fitted orbit; model measured the same way"""
import numpy as np,tilt as M,dip2 as d
q=np.load('d/best.npy'); P=M.P2
def phases(yr):
    x=yr-1995.8-8000/365.25; X=np.full(3000,x)+np.arange(3000)/3000*P/365.25; f=M.model(np.r_[q[:9],0,0,q[11:]],X); p=((8000+X*365.25-6000)/P)%1; o=[]
    for c in (.32,.86): k=np.abs((p-c+.5)%1-.5)<.12; o.append(p[k][f[k].argmin()])
    return o,p,M.model(q,X)
def depth(t,r,e,c):
    p=((t-6000)/P)%1; k=np.abs((p-c+.5)%1-.5)<.16; v=d.V(p,c)
    if (v[k]>.4).sum()<2: return np.nan,np.nan,0
    A=np.c_[np.ones(k.sum()),-v[k]]; w=np.ones(k.sum())
    for _ in range(12): b=np.linalg.lstsq(A*w[:,None],r[k]*w,rcond=None)[0]; z=r[k]-A@b; w=1/(1+(z/e[k]/2)**2)
    W=w[:,None]*A; return b[1],np.linalg.pinv(W.T@W)[1,1]**.5*np.median(e[k]),(v[k]>.4).sum()
t,y=M.t,M.r; yr=1995.8+t/365.25; e=np.full(len(t),M.mad(y)); D=M.D; G=[]
for lo,hi in ((2010,2010.7),(2010.7,2011.1),(2011.1,2011.6),(2011.6,2012.6),(2012.6,2014.5),(2014.6,2016.6),(2016.6,2018.6),(2018.6,2019.4),(2019.4,2020.5),(2021.5,2022.9),(2022.9,2025)): G.append(('OGLE',(yr>lo)&(yr<hi),t,y,e))
G.append(('Gaia',np.ones(len(M.gr),bool),M.g[0],M.gr,np.full(len(M.gr),M.mad(M.gr))))
for n,S in (('TESS',(1,2,3,4)),('TESS',(6,7,8,9)),('TESS',(27,28)),('TESS',(30,31,32)),('TESS',(33,34)),('TESS',(37,39)),('TESS',(61,)),('TESS',(64,65)),('TESS',(67,68,69)),('TESS',(88,89)),('TESS',(93,94,95)),('TESS',(96,97,98))): G.append((n,np.isin(D['s'],S)&(np.abs(D['y']-D['m'])<30),D['t'],D['y']-D['m'],D['e']))
o={'TESS':[],'OGLE':[],'Gaia':[]}
for n,k,T,R,E in G:
    if k.sum()<6: continue
    Y=1995.8+np.median(T[k])/365.25; c,_,_=phases(Y); a=[depth(T[k],R[k],E[k],x) for x in c]; print(n,'%.2f'%Y,' | '.join('dip %d %5.1f+-%.1f%% (%d) at %.3f'%(j+1,*x,z) for j,(x,z) in enumerate(zip(a,c))))
    g=[(x[0],x[1]) for x in a if x[2]>1]
    if g: w=np.array([1/z[1]**2 for z in g]); o[n].append((Y,(w*[z[0] for z in g]).sum()/w.sum()))
for n in o: open(f'p_{n.lower()}.csv','w').write('x,y\n'+''.join('%.2f,%.1f\n'%v for v in o[n]))
L=[]
for Y in np.arange(1990,2034.6,.25):
    c,p,m=phases(Y); L.append((Y,np.mean([depth(6000+p*P,m,np.ones(len(p)),x)[0] for x in c])))
open('p_model.csv','w').write('x,y\n'+''.join('%.2f,%.1f\n'%v for v in L)); print('model',[(a,round(float(b),1)) for a,b in L[::3]])

import macho28 as H
t,r,e=H.light(); s=H.mad(r); yr=1995.8+t/365.25; p=((t-6000)/P)%1; k=(yr<1994)&(p>.7)&(p<.76)&(r<-5); m=[(a,-b) for a,b in zip(yr[k],r[k])]
for lo,hi in ((1996,1998),(1998,2000.2)):
    j=(yr>=lo)&(yr<hi); D2=[H.dip(t[j],r[j],s,c) for c in np.arange(0,1,.005)]; m.append((np.median(yr[j]),max((d[0]/d[1],d[0]) for d in D2 if d[2]>=4)[1]))
open('p_macho.csv','w').write('x,y\n'+''.join('%.2f,%.1f\n'%v for v in m)); print(m)
