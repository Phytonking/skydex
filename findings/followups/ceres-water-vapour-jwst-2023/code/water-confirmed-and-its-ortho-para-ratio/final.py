"""Brightness by distance, number of water molecules along the line of sight, how opaque the gas is, and the chart file."""
from spin import *
A,B=get('001',[0,1,2,3]);KM=2.0170*725.27   # km per arcsec
g27=3.2e-4/2.5524**2                          # photons per second per molecule in the 2.7 micron band (known value at 1 au), at Ceres
s=water.shine(H26,16,'001',2.44/3.44);tot=sum(x[1] for x in s);frac=max(x[1] for x in s if abs(x[0]-2.6794)<.0004)/tot
for r,(a,z) in enumerate([(.2,.5),(.5,.8),(.8,1.2),(1.2,1.6)]):
    x,b=A[r].mean(0),B[r].mean(0);e=np.nanstd(b,0);c,ce=common(x,e,draws(b-np.nanmean(b,0)));N=4*np.pi*c*1e-9/(6.626e-34*2.998e8/2.6794e-6*g27*frac)
    print('ring %.1f-%.1f arcsec = %4.0f-%4.0f km above the edge: %.1f +- %.1f nW/m2/sr, column %.1e per cm2'%(a,z,a*KM,z*KM,c,ce,N/1e4))
nu=1e4/2.6794;Lx=[q for q in H26 if q[3]=='001' and q[4]==(0,0,0) and q[5]==(1,0,1)][0]
sig=Lx[1]*Lx[6]/Lx[7]/(8*np.pi*Lx[0]**2)*.709   # integrated absorption per molecule, cm (all ortho in the lowest level)
for v in(.3,.5):print('opacity of the 2.679 line, speeds spread over %.1f km/s, column 5e13: %.3f'%(v,sig*5e13/2.998e10/(Lx[0]*v/2.998e5)))
# chart: all pointings and rings, own speed taken out
g=np.arange(2.6,2.745,.0004);o=[]
for k,(ob,off) in enumerate((('001',0),('005',-35),('006',-70))):
    q=[]
    for n in(1,2,3):
        w,D,S=load(ob,n)
        for r,wt in enumerate((.12,.2,.43,.24)):
            L=[l*(1+V[ob]/C) for l in ALL];ww,z=fit(w,D,S[r],L)[2];q.append(wt*np.interp(g,ww/(1+V[ob]/C),z))
    o.append(np.sum(q,0)/3/.99+off*3)
for nm,y in zip(('ceres','pallas','hygiea'),o):np.savetxt(f'spec_{nm}.csv',np.c_[g,y],fmt='%.4f,%.1f',header='wavelength micron,light above smooth background MJy/sr (moved down for Pallas by 105 and Hygiea by 210)',comments='')
print([ (round(y.min()),round(y.max())) for y in o])
for (a,z),I in zip([(.2,.5),(.5,.8),(.8,1.2),(1.2,1.6)],(4.1e17,3.6e17,2.5e17,2.2e17)):r=(469.7+(a+z)/2*KM)*1e3;print('straight outflow at 0.5 km/s through the ring at %.0f km from the centre: %.0f kg/s'%(r/1e3,4*r*500*I*18*1.6605e-27))
