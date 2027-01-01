"""HARPS against ESPRESSO for planet c, by season, ESPRESSO zero point split in 2020/2024, and sims of the difference"""
import numpy as np
from multiprocessing import Pool
from gp import *
def k2(d,lab):
    X=design(d[0],d[3]); L,h=best(*d,X,starts=(12,18,30)); _,m,B=solve(*d,h,X); return f'{lab:34s} {len(d[0]):3d} nights K_b {m[0]:.2f}+-{B[0,0]**.5:.2f}  K_c {m[1]:.2f}+-{B[1,1]**.5:.2f}  turn {np.exp(h[2]):.1f} d'
def cut(a): u,lo,hi,lab=a; d=load(u); k=(d[0]>lo)&(d[0]<hi); return k2(tuple(x[k] for x in d),lab)
def sim(s):
    g=np.random.default_rng(s); d=load('he'); t,v,e,I=d; X=design(t,I); L,h=best(*d,X,starts=(18,)); _,m,B=solve(*d,h,X); C=np.linalg.cholesky(cov(t,e,I,h)); o=[]
    for _ in range(6):
        y=X@m+C@g.normal(size=len(t)); r=[]
        for i in'he': k=I==i; Z=design(t[k],I[k]); hh=best(t[k],y[k],e[k],I[k],Z,starts=(18,))[1]; _,q,b=solve(t[k],y[k],e[k],I[k],hh,Z); r+=[q[1],b[1,1]**.5,q[0],b[0,0]**.5]
        o.append(r)
    return o
if __name__=='__main__':
    B=2450000
    with Pool(9) as p:
        for l in p.imap(cut,[('h',B+8000,B+8990,'HARPS before the 2020 closure'),('h',B+8990,B+9300,'HARPS late 2020 - Apr 2021'),('h',B+9300,B+9600,'HARPS later 2021'),('h',B+8990,B+9600,'HARPS after the closure'),('e',B+8000,B+9990,'ESPRESSO 2020'),('e',B+10300,B+10700,'ESPRESSO 2024'),('hep',B+8000,B+9200,'all, first part'),('hep',B+9200,B+11000,'all, second part')]): print(l,flush=True)
        R=np.array(sum(p.map(sim,range(45)),[])); D=R[:,4]-R[:,0]; print('simulated ESPRESSO minus HARPS for c: scatter %.2f m/s; claimed errors %.2f and %.2f'%(D.std(),R[:,1].mean(),R[:,5].mean())); np.savetxt('d/simdiff.csv',D)
