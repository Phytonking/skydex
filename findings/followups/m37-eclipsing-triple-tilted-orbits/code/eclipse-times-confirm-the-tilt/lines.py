"""Chart data, masses, and what comes next."""
from joint import *
T_=times();tt,l,er=T_;r=both((25,1.,T_,1.));x,c,d=r[5],r[6],r[7];inc=np.radians(25);Yr=lambda t:2018.0+(t-1119.5)/365.25
pl=.6233;f=lambda q:(lambda X,Z:x[3]/pl*np.sin(inc)*499.005/60*(X*np.sin(x[4])+Z*np.cos(x[4])))(*kep(q+1802.5,*x[:3]))
print('scale check',np.round(d/f(tt),3)[:3],'clock: P = %.7f d, T0 = BTJD %.5f'%(P1*(1+c[1]/1000/1440),915.87213+(c[0]+c[1]*.9158721)/1440));left=l-c[0]-c[1]*tt/1000
R=pickle.load(open('times.pkl','rb'))
for n,o in(('tess','T'),('ztf','Z'),('gaia','G')):open(f'c_{n}.csv','w').write('y,d\n'+''.join('%.2f,%.2f\n'%(Yr(a),b) for a,b,q in zip(tt,left,R) if q[0][0]==o))
g=np.arange(Yr(0.),2030.01,.1);open('c_line.csv','w').write('y,d\n'+''.join('%.2f,%.3f\n'%(y,f(np.array([1119.5+(y-2018)*365.25]))[0]) for y in g))
for q,a,b,e,m in zip(R,tt,left,er,f(tt)):print('%-9s %.2f late %+.2f +- %.2f orbit %+.2f'%(q[0],Yr(a),b,e,m))
z=np.arange(3290,4400,5.);w=f(z);print('orbit next: earliest %.1f min in %.1f, latest %.1f min in %.1f'%(w.min(),Yr(z[w.argmin()]),w.max(),Yr(z[w.argmax()])))
def root(fm,M):m=np.linspace(.05,3,60000);return m[np.argmin(abs(m**3/(M+m)**2-fm))]
for m1 in(1.52,1.65,1.95):
    for K in(60,64,68):
        m2=root(1.03615e-7*P1*K**3/np.sin(np.radians(88))**3,m1);m3=root((x[3]/pl)**3/(x[0]/365.25)**2,m1+m2);print('bright star %.2f, K %d: close companion %.2f, third star (dark) %.2f'%(m1,K,m2,m3))
