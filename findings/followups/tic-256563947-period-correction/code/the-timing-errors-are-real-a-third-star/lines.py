"""Chart: main eclipse times and two outer orbits that fit them equally well."""
from alone import *
yr=lambda t:2014.5+(t+2457000-2456839)/365.25
f=open('c_pts.csv','w');f.write('year,minutes\n');[f.write('%.3f,%.3f\n'%(yr(a),b)) for a,b in M[:,:2]];f.close()
for nm,P in(('c_a.csv',2300),('c_b.csv',4000)):
    b=best(lambda q:tim((P,q[0],2000+q[1]*P)));x=(P,b.x[0],2000+b.x[1]*P);c,z,r=tim(x,full=True);f=open(nm,'w');f.write('year,minutes\n')
    for t in np.linspace(1690,4700,150):X,Y=kepl(2*np.pi*(t-x[2])/P,x[1]);f.write('%.3f,%.3f\n'%(yr(t),z[0]+z[1]*(t-2600)/1000+z[2]*X+z[3]*Y))
    f.close();print('outer period %d d: chi2 %.1f for %d eclipses'%(P,c,len(M)))
