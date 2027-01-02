"""Gaia DR4 2298656949109480448 up to December 2026: 30-day means of ASAS-SN light, divided by seven neighbours in the same camera."""
import numpy as np,pandas as pd
from astropy.time import Time
from ev import asas
S={k:asas(k) for k in ['f05']+[f'f05n{i}' for i in range(7)]}
def bins(s,step=30.):
    o={}
    for c,q in s.groupby('camera'):
        n=np.floor((q.mjd-58000)/step).astype(int)
        for b,g in q.groupby(n):
            if len(g)>=5:w=1/g.er**2;o[c,b]=((w*g.rel).sum()/w.sum(),max(w.sum()**-.5,1.25*g.rel.std()/len(g)**.5))
    return o
B={k:bins(s) for k,s in S.items()}
def ratio(k,others):
    r={}
    for key,(f,e) in B[k].items():
        v=[B[o][key][0] for o in others if key in B[o]]
        if len(v)>=3:r[key]=(f/np.median(v),np.hypot(e,.015))
    ca={}
    for (c,b),(f,e) in r.items():
        if b<85:ca.setdefault(c,[]).append(f)
    o={}
    for (c,b),(f,e) in r.items():
        if c in ca and len(ca[c])>4:m=np.median(ca[c]);o.setdefault(b,[]).append((f/m,e/m))
    return {b:(np.average([x[0] for x in v],weights=[x[1]**-2 for x in v]),sum(x[1]**-2 for x in v)**-.5,len(v)) for b,v in o.items()}
if __name__=='__main__':
    N=[f'f05n{i}' for i in range(7)];a=ratio('f05',N);cs={n:ratio(n,[m for m in N if m!=n]) for n in N}
    out=[]
    for b in sorted(a):
        if b<78:continue
        t=58000+30*(b+.5);c=[cs[n][b][0] for n in N if b in cs[n]];print('%s %.3f +- %.3f (%d cameras) | neighbours %s'%(Time(t,format='mjd').iso[:7],*a[b],' '.join('%.2f'%v for v in c)))
    np.savetxt('c_now.csv',[(2000+(58000+30*(b+.5)-51544.5)/365.25,a[b][0]) for b in sorted(a)],delimiter=',',fmt='%.3f',header='x,y',comments='')
    np.savetxt('c_nb.csv',[(2000+(58000+30*(b+.5)-51544.5)/365.25,np.median([cs[n][b][0] for n in N if b in cs[n]])) for b in sorted(a)],delimiter=',',fmt='%.3f',header='x,y',comments='')
    from ev import Z
    z=Z[(Z.gaia_dr4==2298656949109480448)&(Z['filter']=='g')];z=z[z.mjd>58000];g=z.groupby(np.floor((z.mjd-58000)/30));z0=10**(-.4*z.fade_mag[z.mjd<58000+30*85].median());np.savetxt('c_z.csv',[(2000+(q.mjd.mean()-51544.5)/365.25,10**(-.4*q.fade_mag.median())/z0) for _,q in g],delimiter=',',fmt='%.3f',header='x,y',comments='')
    b=[(x,a[x]) for x in a if x>=100];w=[v[1][1]**-2 for v in b];print('since January 2026: mean %.3f, %d bins, neighbours %.3f'%(np.average([v[1][0] for v in b],weights=w),len(b),np.median([cs[n][x][0] for x,_ in b for n in N if x in cs[n]])))
