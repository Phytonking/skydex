"""Does ASAS-SN follow ZTF night by night? Lost light in ASAS-SN against lost light in ZTF green on the same night. 1 = same loss, 0 = none, in between = light of neighbours in the large ASAS-SN pixels. Neighbour stars as controls."""
import numpy as np,os
from ev import L,Z
from curve import night
def pair(k,i):
    q=night(k)
    if q is None:return None
    z=Z[(Z.gaia_dr4==int(i))&(Z['filter']=='g')].groupby('mjd').fade_mag.median().reset_index();x=[];y=[];e=[];t=[]
    for r in q.itertuples():
        j=z[abs(z.mjd-r.mjd)<.6]
        if len(j):x.append(1-10**(-.4*j.fade_mag.median()));y.append(1-r.f);e.append(np.hypot(r.e,.02));t.append(r.mjd)
    return np.array(x),np.array(y),np.array(e),np.array(t)
def fit(x,y,e):
    w=1/e**2
    for _ in range(8):
        A=np.c_[x,np.ones(len(x))];C=np.linalg.inv((A*w[:,None]).T@A);p=C@((A*w[:,None]).T@y);r=(y-A@p)/e;w=1/e**2/(1+(r/3)**2)
    return p[0]
if __name__=='__main__':
    R=np.random.default_rng(1)
    for k,i,_,_ in L:
        p=pair(k,i)
        if p is None:continue
        x,y,e,t=p;s=fit(x,y,e);b=[]
        for _ in range(300):j=R.integers(0,len(x),len(x));b.append(fit(x[j],y[j],e[j]))
        c=[]
        for n in range(7):
            if os.path.exists(f'd/{k}n{n}.asas') and os.path.getsize(f'd/{k}n{n}.asas')>5000:
                v=pair(f'{k}n{n}',i);c.append(round(float(fit(*v[:3])),2)) if v is not None else None
        print('%s %s nights %d, with more than 15%% lost in ZTF %d: slope %.2f +- %.2f | neighbours %s'%(k,i,len(x),(x>.15).sum(),s,np.std(b),c),flush=True)
