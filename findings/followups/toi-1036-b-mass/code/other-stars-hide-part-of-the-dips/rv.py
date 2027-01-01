"""The 23 public HARPS nights with our TESS clock: swing, seasons, shuffles, stretched orbit, steady drift"""
import csv,numpy as np
R=list(csv.DictReader(open('entry/v.csv'))); f=lambda k:np.array([float(r[k]) for r in R]); t=f('BJD')-2457000; J=np.geomspace(.3,30,45); T0,P=map(float,open('clock_in.txt').read().split())
def fit(y,e,X):
    W=1/(e**2+J[:,None]**2); A=np.einsum('jn,na,nb->jab',W,X,X); z=np.linalg.solve(A,np.einsum('jn,na,n->ja',W,X,y)[...,None])[...,0]; r=y-z@X.T; L=-.5*(r*r*W).sum(1)+.5*np.log(W).sum(1); i=L.argmax(); return L[i],J[i],z[i],np.sqrt(np.diag(np.linalg.inv(A[i])))
s,c,o=-np.sin(2*np.pi*(t-T0)/P),np.cos(2*np.pi*(t-T0)/P),np.ones(len(t)); g=(t>2400).astype(float)
for n,y,e in (('RVBank',f('RV_mlc_nzp'),f('e_RV_mlc_nzp')),('ESO',f('RV_drs_nzp')-30240,f('e_RV_drs_nzp'))):
    a=fit(y,e,np.c_[o,s]); b=fit(y,e,np.c_[o,s,c]); d=fit(y,e,np.c_[1-g,g,s]); h=fit(y,e,np.c_[o,s,(t-t.mean())/365.25]); z=fit(y,e,o[:,None]); print(n,'K %.2f +- %.2f, left over %.1f m/s, gain %.1f'%(a[2][1],a[3][1],a[1],a[0]-z[0]),'| free phase K %.2f, off by %.3f +- %.3f d'%(np.hypot(*b[2][1:]),np.arctan2(-b[2][2],b[2][1])*P/2/np.pi,b[3][2]/np.hypot(*b[2][1:])*P/2/np.pi),'| level per season K %.2f +- %.2f step %.1f'%(d[2][2],d[3][2],d[2][1]-d[2][0]),'| drift %.1f +- %.1f m/s per year'%(h[2][2],h[3][2]))
    r=np.random.default_rng(1); q=[(lambda u:fit(y[u],e[u],np.c_[o,s])[0]-z[0])(r.permutation(len(y))) for _ in range(5000)]; print('   shuffled: best of 5000 gains %.1f'%max(q))
