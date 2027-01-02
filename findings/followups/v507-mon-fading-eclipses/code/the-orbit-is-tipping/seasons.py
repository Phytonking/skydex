"""Ground and Gaia depths (table of the entry) against the tilt fitted to TESS alone; nothing is adjusted, or only one scale per survey (light of neighbours)."""
import csv
from tilt import *
R={(a[0],a[1],a[2],a[3]):p for a,c,p in pickle.load(open('tilt.pkl','rb'))};Y=lambda t:2018.0+(t-1119.5)/365.25;tm=Y(np.array([1479.3,2214.7,3677.0,4380.7]))
def line(key):
    p=R[key];k=np.polyfit(tm-2022,p[7:11],1);l=p[11];return lambda y:100*(1-l)*(1-curve(*p[:3],np.polyval(k,y-2022),key[2],1e-6).min())
D_=[(r['survey'],float(r['mean_year']),float(r['light_lost_percent']),float(r['error'])) for r in csv.DictReader(open('entry/depth_per_season.csv')) if r['light_lost_percent']]
for key in(('tilt',0,.3,0),('tilt',1,.3,0),('tilt',1,.5,0)):
    f=line(key)
    for s in('ASAS-SN','ZTF','Gaia'):
        q=np.array([x[1:] for x in D_ if x[0]==s]);m=np.array([f(y) for y in q[:,0]]);w=1/q[:,2]**2;c=(w*m*q[:,1]).sum()/(w*m*m).sum();mu=(w*q[:,1]).sum()/w.sum();e=q[:,0]<2018.5
        print(key,'%-8s seasons %2d | as predicted chi2 %.1f | with one scale (%.2f +- %.2f) %.1f | steady depth %.1f'%(s,len(q),(w*(q[:,1]-m)**2).sum(),c,(w*m*m).sum()**-.5,(w*(q[:,1]-c*m)**2).sum(),(w*(q[:,1]-mu)**2).sum()),'| before TESS: %s seen, %s predicted'%([(x[1],x[2]) for x in q[e]],m[e].round(1)))
f=line(('tilt',0,.3,0));z=np.arange(2014.5,2038.1,.5);open('c_line.csv','w').write('y,d\n'+''.join('%.1f,%.3f\n'%(y,max(0,f(y))) for y in z))
for s,n in(('ASAS-SN','asas'),('ZTF','ztf'),('Gaia','gaia')):open(f'c_{n}.csv','w').write('y,d\n'+''.join('%.2f,%.1f\n'%x[1:3] for x in D_ if x[0]==s))
print('forecast, percent:',' '.join('%d:%.1f'%(y,f(y)) for y in range(2027,2040,2)))
