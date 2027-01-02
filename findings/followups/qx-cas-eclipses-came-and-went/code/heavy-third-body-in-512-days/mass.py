"""Mass of the third star from the size of the wobble, and how fast it turns the pair's orbit."""
import numpy as np
from scipy.optimize import brentq
P1,P2=6.00467,511.7
def L(m):return m**3.5 if m<20 else 20**3.5*(m/20)**2.5   # rough light of hot main-sequence stars
def Vb(m):return m**2.3        # rough share in Gaia's band: hot stars give most light outside it
print('pair (suns) | distance pc | wobble au | third star dark | third star an ordinary star (its light included) | wide orbit au | turn in years x cos(tilt) | largest tilt rate deg/yr')
for a_mas,d in((.245,1/.298e-3),(.260,2700.),(.245,2700.)):
    a=a_mas*1e-3*d
    for m1,m2 in((9.,6.),(11.,7.),(13.,13.)):
        M=m1+m2;at=lambda m:((M+m)*(P2/365.25)**2)**(1/3);dark=brentq(lambda m:at(m)*m/(M+m)-a,.1,60)
        f=lambda m:at(m)*(m/(M+m)-Vb(m)/(Vb(m)+Vb(m1)+Vb(m2)))-a
        g=np.linspace(dark,m1,400);v=np.array([f(x) for x in g]);i=np.where(v>0)[0];nor=g[i[0]] if len(i) else np.nan
        r=[]
        for m in(dark,nor):
            e=.11;nod=4/3*(M+m)/m*P2**2/P1/365.25*(1-e*e)**1.5;r.append(nod)
        print('%.0f+%.0f | %.0f | %.2f | %.1f | %s | %.1f | %.0f to %s | %.2f'%(m1,m2,d,a,dark,'%.1f'%nor if nor==nor else 'not possible',at(dark),r[0],'%.0f'%r[1] if r[1]==r[1] else '-',180/r[0]),'(tilt 45 deg: %.2f)'%(360/r[0]*np.sin(np.pi/4)*np.cos(np.pi/4)))
    K=2*np.pi*a*1.495979e8/(P2*86400)*np.sin(np.radians(81.2))/np.sqrt(1-.107**2);print('   swing of the pair as a whole: at least +-%.1f km/s'%K)
print('What can the third body be? Largest wobble (au) an ordinary single star can give, lighter than the brighter star of the pair; and two equal ordinary stars')
for m1,m2 in((9.,6.),(11.,7.),(13.,13.)):
    M=m1+m2;g=np.linspace(.5,m1,300);w=lambda m,n:((M+n*m)*(P2/365.25)**2)**(1/3)*(n*m/(M+n*m)-n*Vb(m)/(n*Vb(m)+Vb(m1)+Vb(m2)));a=np.array([w(m,1) for m in g]);b=np.array([w(m,2) for m in g]);o=[]
    for need in(.66,.82):
        k=np.where(b>=need)[0];o.append('%.2f au from 2 x %.1f suns (turn %.0f yr x cos tilt, at most %.2f deg/yr)'%(need,g[k[0]],*(lambda n:(n,180/n))(4/3*(M+2*g[k[0]])/(2*g[k[0]])*P2**2/P1/365.25*.982)) if len(k) else '%.2f au: not possible (two equal stars reach %.2f)'%(need,b.max()))
    print('%.0f+%.0f: single star at most %.2f au (%.1f suns); needed 0.66 to 0.82.'%(m1,m2,a.max(),g[a.argmax()]),'; '.join(o))
print('light lost in both old eclipses together: %.2f, so the third body has at most %.2f of the light'%(2-10**(-.208)-10**(-.128),1-(2-10**(-.208)-10**(-.128))))
