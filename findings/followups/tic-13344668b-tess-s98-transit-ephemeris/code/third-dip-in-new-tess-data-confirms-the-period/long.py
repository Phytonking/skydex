"""Longer chains for the final shape (middle aperture), other trends, and each dip alone"""
import sys,numpy as np
from multiprocessing import Pool
import fit3 as F
def job(a): n,ap,half,deg,sec,seed,N=a; return n,F.chain((seed,F.data(ap,half,deg,sec),N))
J=[('main','mid',.35,2,(5,98,107),i,1100) for i in range(4)]+[('straight trend','mid',.25,1,(5,98,107),9,700),('bent trend','mid',.45,3,(5,98,107),9,700),('S5 alone','mid',.35,2,(5,),9,1100),('S107 alone','mid',.35,2,(107,),9,1100),('S5 and S107','mid',.35,2,(5,107),9,900)]
with Pool(9) as p: O=p.map(job,J,chunksize=1)
C=[z for n,z in O if n=='main']; M=np.array([c.mean(0) for c in C]); V=np.array([c.var(0) for c in C]); print('main chains agree to %.2f sigma'%(M.std(0,ddof=1)/np.sqrt(V.mean(0))).max()); np.save('d/post.npy',np.concatenate(C)); D=dict(J[i][0:1]+(J[i][4],) for i in range(len(J)))
q=lambda x,f:(f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
for n,Z in [('main',np.concatenate(C))]+O[4:]:
    sec=D[n]; m=len(sec); k,b,L=Z[:,m],Z[:,m+1],Z[:,m+2]; v=np.sqrt((1+k)**2-b*b)/(L/48); rho=(v*F.P/2/np.pi)**3*4*np.pi**2/(F.G*(F.P*86400)**2)/(4/3*np.pi*F.SUN)
    print('%-15s'%n,' '.join('S%d %.5f+-%.5f'%(s,F.GUESS[s]+Z[:,i].mean()/1440,Z[:,i].std()/1440) for i,s in enumerate(sec)),'| size ratio',q(k,'%.4f'),'track',q(b,'%.2f'),'length',q(L,'%.3f'),'density if round',q(rho,'%.1f'))
