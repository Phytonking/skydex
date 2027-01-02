"""Do the single speeds (Gaia's 24, and RAVE of 30 May 2005) lean towards star A, as blended lines would?"""
from faint import *
from scipy.interpolate import interp1d
KC,KA,KP,KB,g=29.9,103.9,15.6,136.6,-41.1
def sp(x,dP=0.,Po=P2):
    w=kep(x,Po,E2,W2,TP2);s=np.sin(2*np.pi*((x-T0)/(P+dP)%1));return w,g-KP*w-KA*s
w,va=sp(t);m=np.arange(len(t))!=11
# speed = zero + k*w + bump(vA - vC); the bump has the shape of a blend: d*exp(-(d/s)^2/2)
def mod(q,w,va):vc=q[0]+q[1]*w;d=va-q[0]-q[1]*w;return vc+q[2]*d*np.exp(-.5*(d/q[3])**2)
e=np.hypot(er,1.5);f=lambda q:((mod(q,w,va)-rv)/e)[m];a=least_squares(lambda q:f(np.r_[q,0,50]),[-43,27]);b=min((least_squares(f,[-43,28,.2,s],bounds=([-60,10,-2,15],[-20,45,2,120])) for s in(25,40,70)),key=lambda r:r.cost)
print('Gaia single speeds: orbit alone chi2 %.1f (rms %.2f km/s); with a pull by A %.1f (rms %.2f), pull %.2f of the gap, reach %.0f km/s, K of C then %.1f'%(2*a.cost,(f(np.r_[a.x,0,50])*e[m]).std(),2*b.cost,(f(b.x)*e[m]).std(),b.x[2],b.x[3],b.x[1]))
rng=np.random.default_rng(0);z=[]
for i in range(300):
    vs=sp(t)[0];ph=rng.uniform();v2=g-KP*w-KA*np.sin(2*np.pi*((t-T0)/P+ph));h=lambda q:((mod(q,w,v2)-rv)/e)[m];z.append(2*a.cost-2*least_squares(h,[-43,28,.2,40],bounds=([-60,10,-2,15],[-20,45,2,120])).cost)
print('  with the phase of A drawn at random (300): gain median %.1f, 95%% %.1f, highest %.1f; real gain %.1f'%(np.median(z),np.percentile(z,95),max(z),2*a.cost-2*b.cost))
T=2453520.5+(9+20/60+53/3600+10+41/60+52/3600)/48-2457000
print('RAVE night BTJD %.2f: RAVE says -51.9 +- 2.8'%T)
for dd in(-.5,0,.5):w1,v1=sp(np.array([T]),0,P2+dd);print('  outer period %+.1f d: orbit alone %.1f, with the pull of A %.1f; A at %.0f'%(dd,mod(np.r_[a.x,0,50],w1,v1)[0],mod(b.x,w1,v1)[0],v1[0]))
