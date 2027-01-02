import numpy as np,pickle
from lcs import raw,SS
from stars import S
O={(n,r):o for n,r,o in pickle.load(open('times.pkl','rb'))};T0,P,E=O['an',2.]
for s in SS:
    t,f=raw('an',s,2.);ph=(t-T0)/P
    H=np.c_[[np.ones(len(t))]+[g(2*np.pi*k*ph) for k in range(1,16) for g in(np.cos,np.sin)]].T
    u=(t-t.mean())/np.ptp(t)*2;H=np.c_[H,np.array([u**k for k in range(1,7)]).T];ok=np.ones(len(t),bool)
    for _ in range(6):
        c=np.linalg.lstsq(H[ok],f[ok],rcond=None)[0];r=f-H@c;sd=1.48*np.median(abs(r[ok]));ok=abs(r)<5*sd
    fr=np.arange(.1,12,.004);A=np.array([abs((r[ok]*np.exp(-2j*np.pi*x*t[ok])).sum())*2/ok.sum() for x in fr]);o=[]
    for i in np.argsort(-A):
        if all(abs(fr[i]-fr[j])>.08 for j in o):o.append(i)
        if len(o)==7:break
    print(s,'left over %.5f'%sd,'typical %.6f'%np.median(A),' '.join('%.3f/d %.2f'%(fr[i],A[i]*1e3) for i in o),'(ppt)')
