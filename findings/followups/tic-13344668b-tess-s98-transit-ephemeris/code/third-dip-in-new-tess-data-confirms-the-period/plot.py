"""Plot data: the three dips laid on each other, and the joint fit"""
import csv,numpy as np, fit3 as F
m=np.median(np.load('d/post.npy'),0); D=F.data(); l,O=F.lnp(m,D,True); k,b,L,u1,u2=m[3:]
print('joint depth in the middle %.2f%%, size ratio %.4f, chi2 per point:'%(100*F.dip(np.array([0.]),k,b,L/24,u1,u2,200)[0],k),' '.join('S%d %.2f'%(s,np.mean(r**2)) for s,x,y,mm,r in O))
for s,x,y,mm,r in O:
    n=1/48; w=np.abs(x)<.17; h=np.floor(x[w]/n); g=csv.writer(open(f'p_s{s}.csv','w'),lineterminator='\n'); g.writerow(['hours','light']); [g.writerow(['%.3f'%(x[w][h==j].mean()*24),'%.3f'%(100*y[w][h==j].mean())]) for j in np.unique(h)]
x=np.linspace(-.17,.17,120); g=csv.writer(open('p_fit.csv','w'),lineterminator='\n'); g.writerow(['hours','light']); [g.writerow(['%.3f'%(a*24),'%.3f'%(100*(1-c))]) for a,c in zip(x,F.dip(x,k,b,L/24,u1,u2,600))]
R=.70*(1+np.random.default_rng(1).normal(0,.03/.70,20000)); z=np.load('d/post.npy'); print('width in Jupiters %.3f +- %.3f'%((z[:20000,3]*R[:len(z)]*9.731).mean(),(z[:20000,3]*R[:len(z)]*9.731).std()))
