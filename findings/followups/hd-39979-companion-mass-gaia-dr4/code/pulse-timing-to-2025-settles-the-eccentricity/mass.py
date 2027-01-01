"""Companion mass from the joint orbit, with errors from redrawn half sectors and visits; light of the companion; neighbour check."""
import numpy as np,joint as J
from joint import *
from multiprocessing import Pool
z=np.load('sol.npz');JT[:]=z['JT'];JA=float(z['JA']);b0=z['b'];ia=np.arange(len(d['y']));it=np.arange(len(tt))
def m2(A,si,P,M1):
    f=(A/AU/si)**3/(P/365.25)**2;m=.3
    for _ in range(60):m=(f*(M1+m)**2)**(1/3)
    return m
def one(s):
    r=np.random.default_rng(s);i,j=(it,ia) if s<0 else (np.sort(r.integers(0,len(it),len(it))),np.sort(r.integers(0,len(ia),len(ia)))) if s else (it,ia)
    c,q,e=fit('ta',i,j,JA,b0);si=np.sqrt(1-q[6]**2);P=np.exp(q[0])*365.25;a1=q[4]/AU/si;al=q[7]/(ra.plx+.053);M=[m2(q[4],si,P,m) for m in(1.58,1.79)];return [P,q[1],np.degrees(q[3])%360,np.degrees(np.arccos(q[6])),np.degrees(q[5])%360,q[4],a1,al,al/a1,(1-al/a1)/(1+1.79/M[1]),*M]
if __name__=='__main__':
    with Pool(5) as p:R=np.array(p.map(one,range(201),chunksize=5))
    for n,v in zip('P e w tilt node delay a_star a_light ratio light_companion M2(1.58) M2(1.79)'.split(),R.T):print(n,'%.4f'%v[0],'redrawn',np.round(np.percentile(v[1:],[.15,16,50,84,99.85]),4))
