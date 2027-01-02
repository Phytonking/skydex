"""Three stars in detail: recovery of 285394121485783808 (2021), rhythm of the 2022 dips of 4185606983283430016, recent state of 4301016538419333376."""
import numpy as np
from scipy.optimize import curve_fit
from astropy.time import Time
from ev import Z,asas
from curve import night
d8=lambda m:Time(m,format='mjd').iso[:10]
# 1 recovery
q=night('f01');z=Z[(Z.gaia_dr4==285394121485783808)&(Z['filter']=='g')];k=(q.mjd>59249)&(q.mjd<59300);j=z[(z.mjd>59249)&(z.mjd<59300)]
t=np.r_[q.mjd[k],j.mjd];f=np.r_[q.f[k]/np.median(q.f[(q.mjd>59150)&(q.mjd<59245)]),10**(-.4*(j.fade_mag-np.median(z.fade_mag[(z.mjd>59150)&(z.mjd<59245)])))];e=np.r_[np.hypot(q.e[k],.02),np.full(len(j),.02)]
nm={'exponential':(lambda t,a,b:1-a*np.exp(-(t-59250.2)/b),(.7,5)),'straight line':(lambda t,a,b:1-np.maximum(a-(t-59250.2)*b,0),(.7,.08)),'power law':(lambda t,a,b:1-a/(1+(t-59250.2)/b),(.7,5))}
before=q[(q.mjd>59238)&(q.mjd<59250.2)];print('285394: before',' '.join('%s %.2f+-%.2f'%(d8(a),b,c) for a,b,c in zip(before.mjd,before.f,before.e)))
for n,(g,p) in nm.items():o,C=curve_fit(g,t,f,p,e);print('  %s: misfit %.1f for %d nights, a %.3f b %.2f +- %.2f'%(n,(((f-g(t,*o))/e)**2).sum(),len(t),o[0],o[1],C[1,1]**.5))
# 2 rhythm
q=night('f12');q=q[(q.mjd>59600)&(q.mjd<59960)];z=Z[(Z.gaia_dr4==4185606983283430016)&(Z['filter']=='g')];z=z[(z.mjd>59600)&(z.mjd<59960)]
for a,b,w in zip(q.mjd,q.f,q.e):
    if w<.12 and a<59800:print('%s %.0f %.2f'%(d8(a),a,b),end=' ')
print()
def pw(t,f,w,Ps):
    o=[];f=f-np.average(f,weights=w)
    for P in Ps:A=np.c_[np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P),np.ones(len(t))]*w[:,None]**.5;r=np.linalg.lstsq(A,f*w**.5,rcond=None)[0];o.append(((A@r)**2).sum())
    return np.array(o)/(w*f*f).sum()
Ps=np.arange(12,60,.1);R=np.random.default_rng(2)
for a,b in((59600,59683),(59683,59800),(59600,59800),(59800,59960)):
    k=(q.mjd>a)&(q.mjd<b);t,f,w=q.mjd[k].to_numpy(),q.f[k].to_numpy(),1/np.hypot(q.e[k],.08).to_numpy()**2
    p=pw(t,f,w,Ps);nl=[pw(t,f[(i:=R.permutation(len(t)))],w[i],Ps).max() for _ in range(200)];print('4185606: %s to %s, %d nights: best period %.1f d, power %.2f; shuffled nights reach it %d of 200'%(d8(a),d8(b),len(t),Ps[p.argmax()],p.max(),(np.array(nl)>=p.max()).sum()))
q0=night('f12',5.);print('   average flux by half year:',' '.join('%s %.2f'%(d8(a),q0.f[(q0.mjd>=a)&(q0.mjd<a+180)].median()) for a in np.arange(58000,61400,180) if ((q0.mjd>=a)&(q0.mjd<a+180)).sum()>3))
# 3 recent
q=night('f14',10.);q=q[q.mjd>60900];print('4301016: since September 2025',' '.join('%s %.2f+-%.2f'%(d8(a),b,c) for a,b,c in zip(q.mjd,q.f,q.e) if c<.12))
q=night('f14',10.,'V');print('   V, faintest',q.sort_values('f').head(5)[['mjd','f','e','n']].round(2).values.tolist())
q=night('f03',1.);k=(q.mjd>60505)&(q.mjd<60560);print('511462 nights',' '.join('%s %.2f+-%.2f'%(d8(a),b,c) for a,b,c in zip(q.mjd[k],q.f[k],q.e[k])))
q=night('f04',3.);k=(q.mjd>60515)&(q.mjd<60600);s=.19;print('4265464 true loss after the neighbours are taken out',' '.join('%s %.2f+-%.2f'%(d8(a),(1-b)/s,c/s) for a,b,c in zip(q.mjd[k],q.f[k],q.e[k])))
