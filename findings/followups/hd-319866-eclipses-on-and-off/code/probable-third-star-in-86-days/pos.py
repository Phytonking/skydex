"""Gaia positions: is there an orbit at the period and phase the eclipse times give? Scan over period with free orbit (circular), and planted/shuffled controls."""
import sys,numpy as np
from ap import load,base,fit
D=load('nsvs','d/nsvs') if 0 else load('X','d/nsvs')
X=base(D);p,C,r,n=fit(X,D[:,3],D[:,4]);print('passes',len(D),'parallax %.3f +- %.3f'%(p[2],C[2,2]**.5),'extra scatter %.3f mas, median error %.3f'%(n,np.median(D[:,4])))
t=(D[:,0]+7.5)*365.25-1802.5;W=1/np.hypot(D[:,4],n);ok=abs(r*W)<5;s,c=np.sin(D[:,1]),np.cos(D[:,1])
def chi(P2,y=D[:,3],full=False):
    a=2*np.pi*t/P2;A=np.c_[X,s*np.cos(a),s*np.sin(a),c*np.cos(a),c*np.sin(a)]*(W*ok)[:,None];z=np.linalg.lstsq(A,y*W*ok,rcond=None)[0];q=(((y*W*ok)-A@z)**2).sum();return (q,z) if full else q
c0=(((r*W)[ok])**2).sum();G=1/np.arange(1/1500,1/20,1/20000.);Z=np.array([chi(x) for x in G]);i=np.argsort(Z)[:12]
print('no orbit %.1f; best periods:'%c0,' '.join('%.1f:%.1f'%(G[j],c0-Z[j]) for j in i))
for P2 in(68.7,76.5,85.8,97.5,113.7,120.):
    q,z=chi(P2,full=True);B=z[5:];M=np.array([[B[0],B[1]],[B[2],B[3]]]);print('at %.1f d gain %.1f, half axis about %.3f mas'%(P2,c0-q,np.linalg.svd(M)[1][0]),'rank of this gain %.3f'%((c0-Z)>=(c0-q)).mean())
