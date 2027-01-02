"""Chart: TESS curve of all sectors folded and scaled to Gaia's depth; Gaia passes of both stars."""
import numpy as np
from fitt import *
from gaia import X,ph
q=np.load('fit.npy');a,b=X.values()
t=np.concatenate([BIN[s][0] for s in S]);z=np.concatenate([BIN[s][1] for s in S]);e=np.concatenate([BIN[s][2] for s in S]);p=ph(t);k=.249/36*100
def w(n,R):open(n,'w').write('phase,light\n'+''.join('%.4f,%.2f\n'%r for r in R))
G=np.unique(np.r_[np.arange(-.24,.75,.02),np.arange(-.03,.031,.004),np.arange(.47,.531,.004)].round(4));o=[]
for c in G:
    h=.002 if min(abs(c),abs(c-.5))<.031 else .01;g=abs(p-c)<h;o.append((c,100+k*np.median(z[g])))
w('c_tess.csv',o);f=np.median(a[:,1]);w('c_star.csv',sorted((ph(u[0]),100*u[1]/f) for u in a));f=np.median(b[:,1]);w('c_nb.csv',sorted((ph(u[0]),100*u[1]/f) for u in b if u[1]/f<1.1))
