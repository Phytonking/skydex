"""How near the edge of the star must the track be, how likely is that, and how far would companions of each mass swing the star?"""
import numpy as np
R,eR,M,eM,P,D=2.09,.16,1.62,.12,94.1787,7.4       # Berger et al. 2020 radius; mass of a star of 6950-7120 K and this size
rng=np.random.default_rng(1);r,m=rng.normal(R,eR,20000),rng.normal(M,eM,20000);a=(m*(P/365.25)**2)**(1/3)*215.03;ar=a/r;print('orbit %.1f star radii (%.1f-%.1f)'%(np.median(ar),*np.percentile(ar,[16,84])))
for k,nm in((.03,'small planet'),(.075,'entry, 8 Earth radii'),(.15,'0.3 Sun star'),(.24,'0.5 Sun star')):
    full=P*24/np.pi*np.arcsin((1+k)/ar);x=np.sin(np.pi*rng.normal(D,.5,20000)/P/24)*ar;b=np.sqrt(np.clip((1+k)**2-x**2,0,None));print('%-22s central dip would last %.1f h; 7.4 h needs track at %.2f (%.2f-%.2f) of the star radius; grazing if above %.2f; share of crossing round orbits that are this short %.0f%%'%(nm,np.median(full),np.median(b),*np.percentile(b,[16,84]),1-k,100*(1-np.median(b)/(1+k))))
    print('     speed-up needed for a central track: %.1f times round-orbit speed -> stretch at least %.2f'%(np.median(full)/D,((q:=np.median(full)/D)**2-1)/(q**2+1)))
for m2 in(.013,.08,.2,.3,.4,.5,.6,.8,1.,1.3,1.6):A=((M+m2)*(P/365.25)**2)**(1/3);print('companion %.3f Suns: star swings %.0f s, %.1f km/s'%(m2,A*m2/(M+m2)*499.0,A*m2/(M+m2)*29.785*365.25/P))
def overlap(b,k):   # dark share, even disc
    if b>=1+k:return 0
    if b<=1-k:return k*k
    a1=np.arccos((b*b+k*k-1)/(2*b*k));a2=np.arccos((b*b+1-k*k)/(2*b));return (k*k*a1+a2-.5*np.sqrt((-b+k+1)*(b+k-1)*(b-k+1)*(b+k+1)))/np.pi
for m2,r2 in((.1,.125),(.2,.22),(.3,.31),(.5,.47)):
    k=r2/R;bs=np.linspace(.6,1+k,4000);d=np.array([overlap(b,k) for b in bs]);o=bs[np.argmin(abs(d-7.5e-4*1.25))];x=np.sqrt((1+k)**2-o**2);print('star of %.1f Suns (%.2f radii): full depth %.0f ppm; loses only 750 ppm at track %.3f, then lasts %.1f h'%(m2,r2,1e6*k*k,o,24*P/np.pi*np.arcsin(x/np.median(ar))))
