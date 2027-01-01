"""At the entry's period, every other starting time: how strong is the weakest of the dips (simple-curve method, in sigma)?"""
import pickle,numpy as np
from cfg import S as CF,N
R=[r for r in pickle.load(open(f'd/scan_{N}.pkl','rb')) if r[1]=='small']; D=[]
for s,_,cs,a,g,e,p,t,y in R: k=np.isfinite(a); D.append((cs[k],a[k]/(1.4826*np.median(abs(a[k]-np.median(a[k]))))))
def weak(P,T):
    o=[]
    for c,z in D:
        for x in T+P*np.arange(np.ceil((c[0]-T)/P),np.floor((c[-1]-T)/P)+1):
            i=np.argmin(abs(c-x))
            if abs(c[i]-x)<1/48: o.append(z[i])
    return len(o),min(o) if o else 0,np.sort(o)
n,m,o=weak(CF['P'],CF['T0']); print(N,'at the clock:',n,'dips, sigma',np.round(o,1),'weakest %.1f'%m)
q=[weak(CF['P'],CF['T0']+x)[:2] for x in np.arange(.4,CF['P']-.4,1/48)]; q=np.array([v for v in q if v[0]>=3]); print('   %d other starting times with 3 dips or more: weakest dip above 2 sigma in %d, highest %.1f'%(len(q),(q[:,1]>2).sum(),q[:,1].max()))
