"""Gaia's single speeds: star in front or companion in front at the dips, with the swing fixed by the positions; shuffled speeds; chart data."""
import csv,numpy as np
from joint import *
def w(f,R):c=csv.writer(open(f,'w',newline=''));c.writerow(['x','y']);c.writerows([[round(float(x),4) for x in r[:2]] for r in R])
for n,K in(('2677',10.5),('5833',5.56)):
    s=setup(n);q=np.load('joint%s.npz'%n)['q'];V=s.V;A=s.shape(q,yr(V[:,0]));W=1/V[:,2]**2
    f=lambda K:(lambda c:((V[:,1]-K*A-c)**2*W).sum())(np.average(V[:,1]-K*A,weights=W));r=s.speeds(q);print(n,'speeds',len(V),'free swing %.1f +- %.1f (+ = star in front)'%r[:2],'| chi2, swing fixed at %.1f: star in front %.1f, companion in front %.1f, no motion %.1f'%(K,f(K),f(-K),f(0)))
    rng=np.random.default_rng(0);x=[]
    for _ in range(5000):U=V.copy();U[:,1:]=V[rng.permutation(len(V)),1:];z=s.speeds(q,U);x.append(z[0]/z[1])
    print('   shuffled speeds: as strongly "star in front" in %d of 5000; scatter %.2f'%((np.array(x)>=r[0]/r[1]).sum(),np.std(x)))
    if n=='5833':
        for a,t in(('18 Sep 2014',2456919.05),('20 May 2015',2457163.3),('30 May 2015',2457173.28)):print('   expected on',a,'%.1f km/s'%(K*s.shape(q,np.array([yr(t)]))[0]))
        ph=((V[:,0]-s.t0)/s.P0)%1;e=np.linspace(0,1,9);B=[]
        for a,b in zip(e[:-1],e[1:]):m=(ph>=a)&(ph<b);B.append((np.average(ph[m],weights=W[m]),np.average(V[m,1]-r[2],weights=W[m]),1/np.sqrt(W[m].sum())));print('   turn %.2f speed %.1f +- %.1f'%B[-1])
        p=np.linspace(0,1,81);y=K*s.shape(q,s.td+p*s.P);w('c_gaia.csv',B);w('c_front.csv',zip(p,y));w('c_back.csv',zip(p,-y))
