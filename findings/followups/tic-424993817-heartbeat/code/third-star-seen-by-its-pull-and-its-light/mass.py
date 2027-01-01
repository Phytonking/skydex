"""Mass of the third star from Gaia's orbit of the light, its share of the light (6.0+-1.2% from free.py), and the tilt; checked against normal stars (dwarf table, d/dw.txt)."""
import numpy as np
from rv2 import OUT
rng=np.random.default_rng(3);n=20000;B=np.load('boot.npy')
R=[l.split() for l in open('d/dw.txt') if l[:1] in 'AFGKM' and 'V' in l.split()[0]];M=[];G=[]
for r in R:
    try:g,m=float(r[13]),float(r[-2])
    except (ValueError,IndexError):continue
    if .1<m<2.2:M.append(m);G.append(g)
M,G=map(np.array,(M,G));o=np.argsort(G);ms=lambda g:np.interp(g,G[o],M[o])
b=B[rng.integers(0,len(B),n)];plx=rng.normal(1.8698+.053,.011,n);L=np.clip(rng.normal(.060,.012,n),.005,1)*.81   # .81: a K0 star gives less of its light in G than in the spectrograph's range, next to an F5 star
ap=rng.normal(1.1956,.0238,n)/plx;P=OUT['P']/365.25;i=np.radians(rng.normal(155.04,3.09,n));e=np.clip(rng.normal(.7274,.0209,n),0,.9)
q=lambda x:np.round(np.percentile(x,[16,50,84]),3).tolist()
Mt=10.973+5*np.log10(plx/100);print('system M_G',q(Mt),'pair stars M_G each',q(Mt-2.5*np.log10((1-L)/2)),'normal star of that light',q(ms(Mt-2.5*np.log10((1-L)/2))));print('third star M_G',q(Mt-2.5*np.log10(np.clip(L,.002,1))),'normal mass',q(ms(Mt-2.5*np.log10(np.clip(L,.002,1)))))
for lab,l in(('dark',0*L),('measured light',L)):
    for mp in(2.6,2.8,3.2):
        m3=np.full(n,.7)
        for _ in range(60):at=((mp+m3)*P*P)**(1/3);aAB=ap+l*at;m3=mp*aAB/(at-aAB)
        K=29.7847*aAB*np.abs(np.sin(i))/P/np.sqrt(1-e*e);print(lab,'pair',mp,'third star',q(m3),'centre swing km/s',q(K),'third star swing',q(K*mp/m3))
e2=b[:,1]**2+b[:,2]**2;f=1.03615e-7*(1-e2)**1.5*(b[:,4]+b[:,5])**2*2.12578;mA,mB=f*b[:,5],f*b[:,4];print('pair: M sin3i',q(mA),q(mB),'sum',q(mA+mB),'ratio',q(mB/mA),'e',q(e2**.5),'w',q(np.degrees(np.arctan2(b[:,2],b[:,1]))))
for mp in(2.6,2.8,3.2):print('tilt of the pair for',mp,q(np.degrees(np.arcsin(np.clip((mA+mB)/mp,0,1)**(1/3)))))
print('centre swing measured',q(b[:,7]),'std',b[:,7].std())
