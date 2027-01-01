"""Radius, mass and density of both planets; levels of the runs of TOI-3185"""
import numpy as np,fit as F
from cfg import S as NS
r=np.random.default_rng(5); q=lambda x,f='%.1f':(f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
Rs,eR,Ms,eM,KK=((2.20,.06,1.50,.09,(('entry speeds, level per run',98.8,4.7),('entry speeds, one level',95.4,4.3),('own speeds, level per run',89.6/.965,5.5))) if NS=='3185' else (1.31,.04,1.03,.09,(('entry speeds',27.1,2.5),('own speeds',20.6/.943,3.3))))
for f in (('small_2_star',) if NS=='3185' else ('small_2_star','small_2_free')):
    Z=np.load(f'd/post{NS}_{f}.npy'); Z=Z[r.integers(0,len(Z),40000)]; N=len(Z); k=Z[:,2]; a=F.aR(np.exp(Z[:,4]),F.P0); si=np.sqrt(1-(Z[:,3]/a)**2); rp=k*r.normal(Rs,eR,N)*109.076; print(NS,f,'size ratio',q(k,'%.4f'),'radius',q(rp,'%.2f'))
    for n,K,e in KK: m=r.normal(K,e,N)/28.4329*(F.P0/365.25)**(1/3)*r.normal(Ms,eM,N)**(2/3)*317.83/si; print('  ',n,'mass',q(m,'%.0f'),'density',q(m/rp**3*5.514,'%.2f'))
if NS=='3185':
    import rv as V
    for n,y,e in (('entry speeds',V.g('velocity_km_s')*1e3,V.g('error')*1e3),('entry line list',V.g('line_list_velocity_km_s')*1e3,V.g('line_list_error')*1e3),('own',V.o('v'),V.o('e'))):
        X=np.c_[V.one,V.LEV[:,0],V.LEV[:,2],V.sn(V.P)]; z=V.fit(y,e,X); print('levels against 2022, %s: 2015 %.0f +- %.0f, 2024 %.0f +- %.0f m/s'%(n,z[2][1],z[3][1],z[2][2],z[3][2]))
