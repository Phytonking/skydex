import sys,json,math,numpy as np; sys.argv=['x']; exec(open('img/f.py').read().split("print('B epochs")[0])
def relp(t): return 360.9+16.3*t-8.4*t*t, -223.2+29.3*t+4.7*t*t
def fitA(d,m,order=2,fl=.5):
    k={x:d[x][m] for x in d}; X=O.base(k,order); W=1/np.hypot(k['s'],fl); c,chi=O.lsq(X,k['y'],W); C=np.linalg.inv((X*W[:,None]).T@(X*W[:,None]))*max(1,chi/(m.sum()-X.shape[1])); return c,C,chi
x,y=relp(A['t']); gp=abs(x*np.sin(A['psi'])+y*np.cos(A['psi']))
def mass(c,C,n=20000,dr=(360.9,-223.2)):
    z=np.random.default_rng(1).multivariate_normal(c[:7],C[:7,:7],n); a=2*np.hypot(z[:,5],z[:,6])/z[:,2]; r=np.hypot(*dr)/z[:,2]; return np.percentile(a*r*r/(4*math.pi**2)*1047.6,[16,50,84]),np.percentile(np.degrees(np.arctan2(z[:,5],z[:,6]))%360,[16,50,84])
print('PA of companion at 2017.5',math.degrees(math.atan2(360.9,-223.2))%360)
for nm,m in(('all',gp>=0),('gap>100',gp>100),('gap>200',gp>200),('gap>300',gp>300),('gap<200',gp<200),('first half',A['t']<0),('second half',A['t']>=0)):
    if m.sum()<15: print(nm,m.sum()); continue
    c,C,chi=fitA(A,m); r=mass(c,C); print(nm,m.sum(),'acc',(2*c[5:7]).round(2),'plx',c[2].round(2),'chi2',round(chi,1),'min mass MJ',r[0].round(1),'PA',r[1].round(1))
