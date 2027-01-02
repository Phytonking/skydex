"""Chart data and spreads of the redrawn dates."""
import numpy as np,re
from sizes import *
for m in('free','same'):
    B=[]
    for l in open('boot.txt'):
        if f' {m} ' in l:g=re.search(r'KA (\S+) KB (\S+) e (\S+) axis (\S+) shift (\S+) d masses A (\S+) B (\S+) (?:light B/A (\S+))?',l).groups();B.append([float(x) if x else np.nan for x in g])
    B=np.array(B)
    if len(B):
        for n,i in(('KA',0),('KB',1),('e',2),('axis',3),('shift in days',4),('mass A',5),('mass B',6),('light B/A',7)):print(m,len(B),n,'middle %.3f, 16-84%% %.3f to %.3f, all %.3f to %.3f'%(np.nanmedian(B[:,i]),*np.nanpercentile(B[:,i],[16,84]),np.nanmin(B[:,i]),np.nanmax(B[:,i])))
K=[float(x) for x in re.findall(r'size ratio A/B (\S+) misfit',open('sizes.txt').read())];M=[float(x) for x in re.findall(r'misfit (\S+) \|',open('sizes.txt').read())];L=[float(x) for x in re.findall(r'light B/A (\S+) surface',open('sizes.txt').read())]
np.savetxt('c_tess.csv',[(l,m-min(M)) for l,m in zip(L,M)][::-1],fmt='%.3f',delimiter=',',header='light,misfit',comments='')
q=sorted(float(x) for x in re.findall(r"'?same'? \d+ .*light B/A (\S+) chi2",open('boot.txt').read()));np.savetxt('c_spec.csv',[(x,0) for x in q],fmt='%.2f',delimiter=',',header='light,height',comments='');print('light ratios of the redraws',len(q),q[0],q[-1])
c=[x for x in np.loadtxt('c_tess.csv',delimiter=',',skiprows=1) if x[1]<50];np.savetxt('c_tess.csv',c,fmt='%.3f',delimiter=',',header='light,misfit',comments='')
