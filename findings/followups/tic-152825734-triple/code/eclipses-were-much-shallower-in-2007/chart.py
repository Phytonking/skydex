"""Chart: depth of the deeper eclipse against the year."""
import numpy as np
from mod import X,at
T=np.arange(-3500,4500,100.);R=np.median([at(i,T)[2] for i in range(0,len(X),8)],0);yr=lambda t:2014.94+np.asarray(t)/365.25
np.savetxt('c_line.csv',np.c_[yr(T),100*R],delimiter=',',header='year,depth',comments='',fmt='%.3f')
K=np.genfromtxt('tess.csv',delimiter=',',names=True);np.savetxt('c_tess.csv',np.c_[yr(K['day']),100*K['B']],delimiter=',',header='year,depth',comments='',fmt='%.3f')
open('c_old.csv','w').write('year,depth\n2007.1,9.55\n');open('c_as.csv','w').write('year,depth\n2016.7,14.00\n2019.9,12.62\n2024.6,20.13\n')
