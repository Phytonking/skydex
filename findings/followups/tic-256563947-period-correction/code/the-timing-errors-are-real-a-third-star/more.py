"""Second eclipses against the main ones; lightest third star and forecasts from the eclipse times alone; same curve tests."""
from alone import *
from astropy.time import Time
S=np.array([(r[2],r[3],r[4],r[0]) for r in O[1.5,1] if r[0] not in BAD]);f=lambda t:np.vander((t-2600)/1000,6)
w=1/M[:,2];z=np.linalg.lstsq(f(M[:,0])*w[:,None],M[:,1]*w,rcond=None)[0];u=(S[:,0]-2600)/1000;m=f(S[:,0])@z
print('second eclipses used',len(S))
for nm,A in(('straight line',np.c_[np.ones(len(u)),u]),('line + size x curve of the main ones',np.c_[np.ones(len(u)),u,m])):
    q=np.linalg.lstsq(A,S[:,1],rcond=None)[0];r=S[:,1]-A@q;s=r.std(ddof=A.shape[1]);print(' ',nm,np.round(q,2),'+-',np.round(s*np.linalg.inv(A.T@A).diagonal()**.5,2),'scatter %.1f min'%s)
d=S[:,1]-m;A=np.c_[np.ones(len(u)),u];q=np.linalg.lstsq(A,d,rcond=None)[0];s=(d-A@q).std(ddof=2);print('  second minus main: drift %.1f +- %.1f min per 1,000 days'%(q[1],s*np.linalg.inv(A.T@A)[1,1]**.5))
B=np.c_[np.ones(len(M)),M[:,4]];q=np.linalg.lstsq(B,M[:,0],rcond=None)[0];print('mean clock of the main eclipses: BTJD %.5f + %.6f n'%(q[0],q[1]))
days=['2025-07-01','2026-07-01','2027-03-01','2027-09-01','2028-03-01'];td=Time(days).jd-2457000
print('forecast, minutes late against 1691.02179 + 15.681331 n on',days)
for P in(1900,2000,2150,2300,2500,2700,3200,4000,6000,9000):
    b=best(lambda q:tim((P,q[0],2000+q[1]*P)));x=(P,b.x[0],2000+b.x[1]*P);c,z,r=tim(x,full=True);X,Y=kepl(2*np.pi*(td-x[2])/P,x[1]);a=np.hypot(z[2],z[3])*60/499.005;m=[]
    for MM in(2.,3.):
        v=.5
        for _ in range(200):v=(a**3/(P/365.25)**2*(MM+v)**2)**(1/3)
        m.append(v)
    print('  P %d chi2 %.1f e %.2f a sin i %.2f au, third star at least %.2f (pair 2 suns) or %.2f (pair 3)'%(P,c,x[1],a,*m),np.round(z[0]+z[1]*(td-2600)/1000+z[2]*X+z[3]*Y,1))
