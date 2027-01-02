"""Chart: ATLAS readings of 2026 against the finding's clock, with our fit."""
import numpy as np
from y26 import AT,cut
from geo import *
B=cut(AT,2026,2027);a,b=dt(B[:,0]);i=list(I).index(86.5);g=np.arange(-.45,.451,.01)
for n,d,s in(('a',a,.01),('b',b,.08)):
    k=abs(d)<.45;np.savetxt(f'c_{n}.csv',np.c_[24*d[k],100*B[k,1]][np.argsort(d[k])],delimiter=',',header='hours,light',comments='',fmt='%.3f');np.savetxt(f'c_l{n}.csv',np.c_[24*g,100*(1-L(i,g-s))],delimiter=',',header='hours,light',comments='',fmt='%.3f')
