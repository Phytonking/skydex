"""Radii, masses, brightness against Gaia distance; next eclipses"""
import numpy as np,rv as R
B=np.load('d/pboot.npy'); V=np.load('d/boot.npy'); r=np.random.default_rng(1); n=20000; b=B[r.integers(0,len(B),n)]; v=V[r.integers(0,len(V),n)]
e=np.hypot(b[:,5],b[:,6]); si=np.sqrt(1-b[:,4]**2); K=v[:,0]+v[:,1]; P=33.27789; a=K*86400*P*np.sqrt(1-e*e)/(2*np.pi*si)/695700; m=1.0361e-7*(1-e*e)**1.5*K**2*P/si**3
f=lambda n,x:print(n,'%.3f (95%%: %.3f to %.3f)'%(np.median(x),*np.percentile(x,[2.5,97.5])))
f('separation Rsun',a); f('M1',m*v[:,1]); f('M2',m*v[:,0]); f('R1',a*b[:,2]); f('R2',a*b[:,3]); f('light ratio G',b[:,9]*(b[:,3]/b[:,2])**2)
q=R.BEST; a0=(q[0]+q[1])*86400*P*np.sqrt(1-.3853**2)/(2*np.pi)/695700; print('best fit: a %.2f R1 %.3f R2 %.3f'%(a0,a0*.02378,a0*.02127)); M=5*np.log10(100/1.8776)*-1+5*0; print('G abs without dust %.2f'%(12.589-5*np.log10(1000/1.8776/10)))
import datetime as dt
gap=23.37
for k in range(48,53):
    for nme,o in (('A',0),('B',gap)): print(nme,dt.datetime(2014,12,8,12)+dt.timedelta(days=2773.5+k*P+o))
# normal dwarfs of the measured masses (Pecaut & Mamajek table): mass, M_G, BP-RP, M_K, radius
T=np.array([(1.25,3.56,.640,2.50,1.359),(1.21,3.66,.670,2.579,1.324),(1.18,3.90,.694,2.76,1.221),(1.13,4.105,.719,2.915,1.167),(1.06,4.325,.784,3.043,1.100),(1.03,4.462,.803,3.120,1.060)])[::-1]
def sky(m1,m2,r1,r2):
    I=lambda m,k:np.interp(m,T[:,0],T[:,k]); L=[]
    for k in (1,3): L.append(-2.5*np.log10(sum(10**(-.4*(I(m,k)-5*np.log10(r/I(m,4)))) for m,r in ((m1,r1),(m2,r2)))))
    return L[0],L[1],(I(m1,2)+I(m2,2))/2,I(m1,4),I(m2,4)
g,k,c,n1,n2=sky(1.195,1.077,a0*.02378,a0*.02127); ex=1.172-c; ag=1.89*ex; av=2.4*ex; ak=.114*av; dm=5*np.log10(100/1.8776)
print('expected M_G %.2f M_K %.2f colour %.2f; reddening %.2f, A_G %.2f A_K %.2f; seen M_G %.2f M_K %.2f'%(g,k,c,ex,ag,ak,12.589-dm-ag,10.583-dm-ak)); print('distance from G %.0f pc, from K %.0f pc, Gaia %.0f'%(10*10**(.2*(12.589-ag-g)),10*10**(.2*(10.583-ak-k)),1000/1.8776)); print('normal radii %.2f %.2f'%(n1,n2))
