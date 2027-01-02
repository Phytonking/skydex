"""Are neighbouring eclipses alike? Test of the doubled period (4.99 days)."""
import pickle,numpy as np
o=[o for n,r,o in pickle.load(open('times.pkl','rb')) if n=='tic' and r==2.][0]
for nm,R in zip(('main','second'),o[2]):
    e=np.array([r[1] for r in R])%2;D=np.array([r[4] for r in R])*100;print(nm,'light lost in even and odd eclipses:',' | '.join('%.2f +- %.2f%% (%d)'%(D[e==k].mean(),D[e==k].std(ddof=1)/sum(e==k)**.5,sum(e==k)) for k in(0,1)))
