import numpy as np
C={12:.02,39:-.06,65:.05,103:-.16}
for f in ('times.txt','times_ap0.txt','times_ap2.txt'):
    R=[l.split() for l in open(f) if ' +- ' in l and l[:2] in('A ','B ')]; n=np.array([int(r[1]) for r in R]); k=np.array([r[0]=='B' for r in R]); e=np.hypot([float(r[4]) for r in R],.6); s=np.where(n<-150,12,np.where(n<-50,39,np.where(n<50,65,103))); t=np.array([float(r[2]) for r in R])*1440+np.array([C[x] for x in s]); X=np.c_[~k,k,n].astype(float); b=np.linalg.lstsq(X/e[:,None],t/e,rcond=None)[0]; r=t-X@b
    print(f,'late (min):',' '.join('S%d %.2f+-%.2f'%(x,np.average(r[s==x],weights=1/e[s==x]**2),1/np.sqrt((1/e[s==x]**2).sum())) for x in (12,39,65,103)))
