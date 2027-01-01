"""Parallax from orbit size on the sky / orbit size from speeds, minus Gaia's parallax, for giants with light (low-mass) companions, which give no light."""
import csv,numpy as np
R=list(csv.DictReader(open('d/dyn.csv')));f=lambda k:np.array([float(r[k]) if r[k] else np.nan for r in R])
P,e,i,a,ea,k,ek=f('period'),f('eb'),np.radians(f('inclination')),f('semi_major_axis'),f('semi_major_axis_error'),f('k1'),f('ek1')
A=k/29.7847*P/365.25*np.sqrt(1-e*e)/np.sin(i);d=a/A;s=d*np.sqrt((ea/a)**2+(ek/k)**2+(np.radians(f('inclination_error'))/np.tan(i))**2+(e*f('eeb')/(1-e*e))**2);off=d-f('parallax');s=np.hypot(s,f('parallax_error'));m2,G,tb=f('m2'),f('gmag'),-f('tb')
ok=(abs(f('pb')/P-1)<.02)&(np.sin(i)>.4)&(s<.08)&np.isfinite(off);ok&=abs(f('inclination')-90)>=0
print('stars',len(R),'usable',ok.sum(),'Gaia own correction',np.nanmedian(tb[ok]));rng=np.random.default_rng(0);out=[]
def show(n,m):
    x,w=off[m],1/(s[m]**2+.01**2)
    for _ in range(4):mu=np.sum(w*x)/w.sum();g=abs(x-mu)*np.sqrt(w)<4;x,w=x[g],w[g]
    b=[(lambda j:np.sum(w[j]*x[j])/w[j].sum())(rng.integers(0,len(x),len(x))) for _ in range(1000)];print(f'{n:34s} n {m.sum():4d} offset mean {mu:+.4f} +- {np.std(b):.4f} median {np.median(off[m]):+.4f} chi2/n {np.mean((x-mu)**2*w):.2f} plx median {np.median(f("parallax")[m]):.2f}');out.append((n,m.sum(),round(mu,4),round(np.std(b),4)))
for lo,hi in((0,.5),(.5,.7),(.7,.9),(.9,1.2),(1.2,1.7)):show(f'companion {lo}-{hi}',ok&(m2>lo)&(m2<=hi))
L=ok&(m2<=.65)
for lo,hi in((8,10),(10,11),(11,12),(12,13)):show(f'companion<0.65, G {lo}-{hi}',L&(G>lo)&(G<=hi))
pl=f('parallax')
for lo,hi in((0,.8),(.8,1.5),(1.5,3),(3,20)):show(f'companion<0.65, parallax {lo}-{hi}',L&(pl>lo)&(pl<=hi))
csv.writer(open('dyn_sum.csv','w')).writerows([('group','n','offset_mas','err')]+out)
z=(off-.053)/np.hypot(s,.0);c=ok&(m2<=.5);print('controls below 0.5 Msun: n',c.sum(),'below -3.1 sigma:',(z[c]<-3.1).sum(),' above +3.1:',(z[c]>3.1).sum(),' scatter (MAD)',round(1.4826*np.median(abs(z[c]-np.median(z[c]))),2))
g=ok&(m2>1.35)&(m2<1.7);print('companions 1.35-1.7: n',g.sum(),'within 1.5 sigma of dark:',(abs(z[g])<1.5).sum())
ids=np.array([r['source_id'] for r in R])
for i in('4677064873898524800','5478052665165275776','5286476512216959232','6362128458495488512','5468674518174169984'):
    j=np.where(ids==i)[0]
    for q in j:print(i,'offset %.3f+-%.3f  z from dark %.1f'%(off[q],s[q],z[q]),'usable',ok[q],'Gaia light',R[q]['fluxratio'],R[q]['fluxratio_lower'],R[q]['fluxratio_upper'])
with open('chart_ctl.csv','w') as h:
    h.write('companion_msun,offset_mas\n')
    for q in np.where(ok&(m2<1.7))[0][::4]:h.write(f'{m2[q]:.3f},{off[q]:.4f}\n')
with open('chart_med.csv','w') as h:
    h.write('companion_msun,offset_mas\n')
    for lo in np.arange(.2,1.7,.1):
        m=ok&(m2>lo)&(m2<=lo+.1)
        if m.sum()>10:h.write(f'{np.median(m2[m]):.3f},{np.median(off[m]):.4f}\n')
