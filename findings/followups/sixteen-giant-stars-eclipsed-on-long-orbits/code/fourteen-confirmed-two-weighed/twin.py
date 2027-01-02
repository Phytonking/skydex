"""TYC 3666-1106-1 again: light share from Gaia's positions and line strengths, then sizes and next eclipses at that share."""
import numpy as np
from astropy.time import Time
from two import mk
s=mk('s03');o=np.genfromtxt('c_share.csv',delimiter=',');X=np.genfromtxt('d/post_s03.csv',delimiter=',');a=np.median(X[:,-1]);f=np.median(X[:,-2]/(X[:,-2]+X[:,-3]));A=a/215.03*(.910+.03)
print('orbit %.3f mas, star 2 has %.3f of the mass; light path +-0.035 +- 0.008 mas asks for a share of %.3f or %.3f (+- %.3f)'%(A,f,f-.035/A,f+.035/A,.008/A))
for l,c,*q in o:
    if .45<l<.57:
        q=np.array(q);P=q[0];n=[x+np.ceil((4412-x)/P)*P for x in(q[1],s.conj2(q))];u=np.linspace(-15,15,1201);d=[(s.loss(q,x+u,'GG',l)>1e-4).sum()*.025 for x in(q[1],s.conj2(q))];print('share %.2f: P %.3f radii %.1f and %.1f suns; next deep %s, next shallow %s; lengths %.1f and %.1f d'%(l,P,q[6]*a,q[7]*a,*[Time(x+2457000,format='jd').iso[:16] for x in n],*d))
