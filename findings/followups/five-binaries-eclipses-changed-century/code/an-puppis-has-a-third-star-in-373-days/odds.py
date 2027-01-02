"""How often would random delays (one per TESS visit, neighbouring sectors together, same size as the real ones) fit the Gaia orbit as well as the real eclipse times do, with a size within 30%?"""
import numpy as np
from multiprocessing import Pool
from strict4 import *
VIS={'an':{108:0,109:0,110:0,111:0},'cw':{9:1,10:1,35:2,36:2,62:3,63:3,89:4,90:4},'as':{6:1,33:2,87:3,111:4},'dn':{16:1,17:1,56:2,57:2,76:3,77:3,83:4,84:4},'v1216':{12:1,39:2,66:3,93:4,103:5}}
def run1(n):
    L=sect(n);G=Sky(load('X','d/'+n));x=fitp(G,OUT[n],E0[n]).x;z=G.lin(x[:3],x[3])[0];e=elements(z);sh=shape(x,np.radians(e[2]),L[:,0]);ex=e[0]/z[2]*np.sin(np.radians(e[1]))*499.005/60;c,k,s=size(L,sh);c0=size(L,None)[0];g=np.random.default_rng(2);v=np.array([VIS[n].get(int(a),int(a)) for a in L[:,4]]);u=sorted(set(v));N=4000;a=b=0
    w=1/L[:,2]
    for _ in range(N):
        d=dict(zip(u,g.normal(size=len(u))*3));y=np.array([d[q] for q in v])
        M=L.copy();M[:,1]=y;c1=size(M,None)[0];M[:,1]*=(c0/c1)**.5   # same misfit to a steady clock as the real times
        cc,kk,_=size(M,sh);f=cc<=c;a+=f;b+=f and .7<abs(kk)/ex<1/.7
    return n,len(u),c0,c,abs(k)/ex,a/N,b/N
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(run1,('cw','as','v1216','dn')):print('%-5s %d visits, misfit %.0f -> %.0f, size %.2f of expected | random delays fit as well in %.1f%%, and with the right size in %.1f%%'%(*r[:5],100*r[5],100*r[6]),flush=True)
