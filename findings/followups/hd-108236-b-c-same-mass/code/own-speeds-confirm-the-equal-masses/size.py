"""Masses and densities from the swings in d/K.npy (star 0.869+-0.050 Sun, Bonfanti et al. 2021; radii Hoyer et al. 2022), against an iron-free rock ball and an Earth-like ball (Zeng et al. 2016)"""
import numpy as np
from gp import PL
K=np.load('d/K.npy'); g=np.random.default_rng(1); n=len(K); Ms=g.normal(.869,.05,n)
G,MS,ME,RE=6.6743e-11,1.98841e30,5.9722e24,6.3781e6; D={}
for j,(p,R,e) in enumerate((('b',1.587,.028),('c',2.122,.025))):
    P=PL[p][0]*86400; M=K[:,j]*(P/2/np.pi/G)**(1/3)*(Ms*MS)**(2/3)/ME; r=g.normal(R,e,n); rho=M*ME/(4/3*np.pi*(r*RE)**3)/1000; D[p]=(M,rho); k=M>.1
    rock=1.07*M[k]**(1/3.7); ear=(1.07-.21*.325)*M[k]**(1/3.7); print(f'{p}: mass {M.mean():.2f}+-{M.std():.2f} Earths, density {rho.mean():.2f}+-{rho.std():.2f}; radius minus pure rock {np.mean(r[k]-rock):.3f} = {np.mean(r[k]-rock)/np.std(r[k]-rock):.1f} sigma; minus Earth-like {np.mean(r[k]-ear):.3f} = {np.mean(r[k]-ear)/np.std(r[k]-ear):.1f} sigma')
q=D['c'][0]/D['b'][0]; print('mass ratio c/b %.2f, 68%% %.2f-%.2f, 95%% %.2f-%.2f'%(np.median(q),*np.percentile(q,[16,84,2.5,97.5]))); print('density b above c in %.4f of draws; difference %.2f+-%.2f'%(np.mean(D['b'][1]>D['c'][1]),np.mean(D['b'][1]-D['c'][1]),np.std(D['b'][1]-D['c'][1])))
for j,p in enumerate('def'): P=PL[p][0]*86400; M=K[:,2+j]*(P/2/np.pi/G)**(1/3)*(Ms*MS)**(2/3)/ME; print(p,'mass %.1f+-%.1f, 95%% below %.1f (positive draws only)'%(M.mean(),M.std(),np.percentile(M[M>0],95)))
