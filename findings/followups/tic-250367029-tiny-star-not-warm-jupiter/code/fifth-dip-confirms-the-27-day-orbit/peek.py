"""Start of sector 102, hourly means (rule written before: 0.2-0.5% low until 4127.43 +- 0.03, flat afterwards)"""
import numpy as np
z=np.load('d/lc_102.npz')
for ap in ('small','mid','large'):
    t,y,q=z['t'],z[ap],z['q']; k=(t>4127.9)&(t<4129.5)&(q==0); p=np.polyfit(t[k]-4128,y[k],1); r=100*(y/np.polyval(p,t-4128)-1); print(ap,' '.join('%.2f:%.2f(%d%s)'%(a+.02,r[w].mean(),w.sum(),'*' if (q[w]!=0).mean()>.5 else '') for a in np.arange(4127.0,4128.3,.0417) for w in [(t>=a)&(t<a+.0417)] if w.sum()))
k=z['t']<4128.3; print('sky',np.round(z['sky'][k][::12]))
