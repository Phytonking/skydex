"""Which orbits of a third body give the drift of 2014-2019 and steady eclipses in 2022-2024? Round and oval orbits, by least squares on both."""
import pickle,csv,numpy as np
from scipy.optimize import brentq
x=np.load('x1.npy');q=np.array([[float(a) for a in r] for r in list(csv.reader(open('c_mean.csv')))[1:]]);tv=(q[:,0]-2014.9993)*365.25+23.5;v=q[:,1];ev=np.full(len(v),1.45)
R=pickle.load(open('ecl.pkl','rb'));k=np.array([r[1] for r in R]);t=np.array([r[3] for r in R]);y=np.array([r[4] for r in R]);e=np.array([r[5] for r in R])
M=2.15+1.91
def orb(t,P,ec,Tp):
    L=(2*np.pi*(t-Tp)/P+np.pi)%(2*np.pi)-np.pi;E=L+ec*np.sin(L)
    for _ in range(30):E=E-(E-ec*np.sin(E)-L)/(1-ec*np.cos(E))
    return np.cos(E)-ec,np.sqrt(1-ec*ec)*np.sin(E),-np.sin(E)/(1-ec*np.cos(E)),np.sqrt(1-ec*ec)*np.cos(E)/(1-ec*np.cos(E))
def chi(P,ec,Tp):
    n=2*np.pi/P*149597870.7/86400   # au -> km/s
    X,Y,Vx,Vy=orb(tv,P,ec,Tp);A1=np.c_[np.ones(len(tv)),0*tv,0*tv,0*tv,n*Vx,n*Vy]/ev[:,None]
    X,Y,_,_=orb(t,P,ec,Tp);c=499.005/60;A2=np.c_[0*t,k==0,k==1,(t-3200)/1000,c*X,c*Y]/e[:,None]
    A=np.r_[A1,A2];b=np.r_[v/ev,y/e];z=np.linalg.lstsq(A,b,rcond=None)[0];r=b-A@z;return r@r,z
if __name__=='__main__':
    A=np.c_[np.ones(len(tv)),(tv-950)/1000];z=np.linalg.lstsq(A,v,rcond=None)[0];print('numbers',len(v)+len(y),'straight drift alone: speeds chi2 %.1f'%(((v-A@z)/1.45)**2).sum())
    o=[]
    for P in np.geomspace(1500,30000,45):
        for ec in(0.,.3,.6):
            for f in np.arange(0,1,1/(1 if ec==0 else 24)):
                c,z=chi(P,ec,1000+f*P);a=np.hypot(*z[4:]);fm=a**3/(P/365.25)**2
                try:m=brentq(lambda m:m**3/(M+m)**2-fm,1e-4,1e4)
                except ValueError:m=np.nan
                o.append((c,P/365.25,ec,a,m))
    o=np.array(o);b=o[o[:,0].argmin()];print('best: chi2 %.1f period %.1f yr ovalness %.1f pair moves %.1f au, third body at least %.1f suns'%tuple(b))
    for d in(1,4,9):
        g=o[o[:,0]<b[0]+d];print('within +%d: period %.0f to %.0f yr, least mass %.1f to %.1f suns'%(d,g[:,1].min(),g[:,1].max(),g[:,4].min(),g[:,4].max()))
    for ec in(0.,.3,.6):
        g=o[o[:,2]==ec];h=g[g[:,0].argmin()];print('ovalness %.1f: best chi2 %.1f at %.1f yr, least mass %.1f'%(ec,h[0],h[1],h[4]))
    gr=x[7]/1000*365.25;print('pull along the line of sight %.2f km/s a year; on the sky %.2f +- %.2f km/s a year (0.0398 +- 0.0056 mas/yr^2 at 714 pc), if the third body is dark'%(gr,.0398*.714*4.74,.0056*.714*4.74))
    x1=.9625 if 0 else np.sin(np.radians(80.9))**3;print('masses %.2f +- %.2f and %.2f +- %.2f suns'%(2.069/x1,2.069/x1*.035,1.840/x1,1.840/x1*.035))
