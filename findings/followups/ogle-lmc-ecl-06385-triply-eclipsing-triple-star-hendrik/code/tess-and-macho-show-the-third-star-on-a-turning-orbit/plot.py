"""Plot data: day of each crossing in the 143.3-day cycle, by year, and the turning orbit"""
import numpy as np,orb,chk
w=lambda f,R:open(f,'w').write('x,y\n'+''.join('%.2f,%.2f\n'%r for r in R))
E=orb.E; s=E[E.dtype.names[-1]]; yr=1995.8+orb.t/365.25
for i,n in ((0,'macho'),(1,'ogle'),(2,'tess')): w(f'p_{n}.csv',[(a,b) for a,b,c in zip(yr,orb.day,s) if c==i])
q=chk.best[1]
for B,n in ((False,'a'),(True,'b')):
    T=sorted({round(float(chk.when(q,k,B)),2) for k in range(-80,15)}); w(f'p_model_{n}.csv',[(1995.8+t/365.25,(t-9924.2+20)%143.3-20) for t in T[::3]])
