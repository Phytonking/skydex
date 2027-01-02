"""Chart data and the spread of the redrawn dates."""
import numpy as np,re
B=[[float(x) for x in re.search(r'K1 (\S+) K2 (\S+) mean (\S+) e (\S+) axis (\S+) phase (\S+) d masses (\S+) (\S+) share (\S+)',l).groups()] for l in open('boot.txt')];B=np.array(B)
for n,i in(('K1',0),('K2',1),('e',3),('axis',4),('bright star',6),('companion',7),('light share',8)):print('%d redraws, both stars together: %s %.3f +- %.3f, from %.3f to %.3f'%(len(B),n,B[:,i].mean(),B[:,i].std(),B[:,i].min(),B[:,i].max()))
y=np.arange(1940,2031,2.)
for n,f in(('new',lambda y:177.495+1.671*(y-2022.05)),('old',lambda y:92.5+360/137*(y-1970.5))):np.savetxt(f'c_{n}.csv',np.c_[y,f(y)],fmt='%.2f',delimiter=',',header='year,axis',comments='')
open('c_past.csv','w').write('year,axis\n1941.0,15\n1970.5,92.5\n');open('c_tess.csv','w').write('year,axis\n2022.05,177.5\n');open('c_gaia.csv','w').write('year,axis\n2017.5,171.4\n2017.5,174.7\n2017.5,181.2\n')
