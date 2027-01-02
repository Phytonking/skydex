"""What the orbit of AN Pup means: mass of the third star and how fast it can tip the pair. Uses the redraws of phys.py."""
import numpy as np
B=np.load('phys_an.npy')[1:];P,e,i,O,a=B[:,0],B[:,1],B[:,4],np.degrees(B[:,5]),B[:,6]
f=(a*np.sin(i))**3/(P/365.25)**2;print('mass function %.3f+-%.3f'%(np.median(f),f.std()))
for M in(5.,7.,9.,12.):
    m=np.ones(len(f))*2
    for _ in range(200):m=(a**3/(P/365.25)**2*(M+m)**2)**(1/3)
    aout=((M+m)*(P/365.25)**2)**(1/3);Pp=4/3*(M+m)/m*P**2/2.668238/365.25*(1-e*e)**1.5
    r=[]
    for Pn,ii,ee in zip(Pp,np.degrees(i),e):
        d=np.radians(np.arange(0,360,1.));x=np.radians(67.5);y=np.radians(ii);cm=np.cos(x)*np.cos(y)+np.sin(x)*np.sin(y)*np.cos(d);r.append(np.abs(360/Pn*cm*np.sin(y)*np.sin(d)))
    r=np.array(r);mx=r.max(1);dd=np.arange(360);ok=(np.median(r,0)>.2)&(np.median(r,0)<.3);x=np.radians(67.5);cm=np.degrees(np.arccos(np.cos(x)*np.cos(np.pi/2)+np.sin(x)*np.cos(np.radians(dd))))
    print('pair %.0f suns: third star %.2f+-%.2f suns, distance from pair %.2f au, one full turn of the pair orbit %.0f+-%.0f yr / cos(tilt); tilt of the eclipse angle can change by up to %.2f+-%.2f deg/yr; 0.2-0.3 deg/yr for mutual tilts %s'%(M,np.median(m),m.std(),np.median(aout),np.median(Pp),Pp.std(),np.median(mx),mx.std(),('%.0f to %.0f deg (or mirror)'%(cm[ok&(cm<=90)].min(),cm[ok&(cm<=90)].max()) if ok.any() else 'none')))
lo=np.degrees(i);print('smallest angle between the two orbits (pair seen at 67.5 or 112.5): median %.0f deg, 5%% low %.0f'%(np.median(np.minimum(abs(lo-67.5),abs(lo-112.5))),np.percentile(np.minimum(abs(lo-67.5),abs(lo-112.5)),5)))
