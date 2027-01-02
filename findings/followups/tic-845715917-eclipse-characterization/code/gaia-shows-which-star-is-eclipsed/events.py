"""Light lost in every single eclipse, and a yardstick: the same measurement at places with no eclipse."""
import numpy as np
from fitt import *
q=np.load('fit.npy')
def depth(c,w):
    o=[]
    for s in S:
        t,z,e=BIN[s];x=t-T0-q[1]-c;n=np.round(x/q[0]);y=x-n*q[0]
        for k in sorted(set(n)):
            g=(n==k)&(abs(y)<.03)
            if g.sum()<8*(1 if EXP.get(s,200)>600 else 1) and g.sum()<3:continue
            if np.ptp(y[g])<.04:continue
            o.append((s,int(k),-(z[g]/e[g]**2).sum()/(1/e[g]**2).sum(),(1/e[g]**2).sum()**-.5))
    return o
def show(nm,o,p=False):
    v=np.array([a[2] for a in o]);k=np.array([a[1] for a in o])%2;e=np.array([a[3] for a in o]);E,O=v[k==0],v[k==1]
    print('%-22s %d events, mean %.1f, scatter %.1f (own error %.1f) | even %.1f +- %.1f (%d) odd %.1f +- %.1f (%d) | difference %.1f sigma'%(nm,len(v),v.mean(),v.std(ddof=1),np.median(e),E.mean(),E.std(ddof=1)/len(E)**.5,len(E),O.mean(),O.std(ddof=1)/len(O)**.5,len(O),(E.mean()-O.mean())/np.hypot(E.std(ddof=1)/len(E)**.5,O.std(ddof=1)/len(O)**.5)))
    if p:print('   ',' '.join('%d:%d:%.1f'%a[:3] for a in o))
if __name__=='__main__':
    show('main',depth(0,0),1);show('second',depth(q[2],0),1)
    for f in(.1,.15,.2,.25,.3,.35,.4,.6,.65,.7,.75,.8,.85,.9):show('no eclipse %.2f'%f,depth(f*q[0],0))
