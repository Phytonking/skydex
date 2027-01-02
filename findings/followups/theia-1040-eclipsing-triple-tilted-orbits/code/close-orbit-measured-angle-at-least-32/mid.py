"""Time of the main eclipse in every TESS sector: one shape (flat-bottomed, two steps of smooth sides) shared by all sectors, depth, time and a local slope free."""
import pickle,numpy as np,sys
from scipy.optimize import least_squares
from lc import P,T0,SS
LC=pickle.load(open('lc.pkl','rb'))
def shape(h,a,b):
    """trapezoid with rounded corners: flat half-length a, total half-length b (hours)"""
    x=np.clip((b-abs(h))/(b-a),0,1);return x*x*(3-2*x)
HS=None
def sm(h,a,b,dt):
    n=9;o=0
    for q in (np.arange(n)+.5)/n-.5:o=o+shape(h+q*dt*24,a,b)
    return o/n
def get(s,rad,phase=0.,win=5.):
    _,_,t,ph,y,sd,dt,T=[x for x in LC if x[0]==s and x[1]==rad][0];E=np.round((t-T0)/P-phase);h=(t-T0-(E+phase)*P)*24;k=abs(h)<win;return t[k],h[k],y[k],E[k],dt,sd
def fitall(rad,SS=SS,phase=0.):
    D=[get(s,rad,phase) for s in SS]
    def model(p,d,i):
        t,h,y,E,dt,sd=d;dep,c,sl=p[2+3*i:5+3*i];return None
    def res(p):
        o=[]
        for i,(t,h,y,E,dt,sd) in enumerate(D):
            f=1-p[2+2*i]*sm(h-p[3+2*i],p[0],p[1],dt);r=y-f
            for e in np.unique(E):
                q=E==e;X=np.c_[np.ones(q.sum()),h[q]];r[q]-=X@np.linalg.lstsq(X,r[q],rcond=None)[0]
            o.append(r/sd*np.sqrt(dt*24*3))
        return np.concatenate(o)
    p0=[.15,1.7]+[.14,0.]*len(SS);return least_squares(res,p0,loss='soft_l1',x_scale='jac'),D
if __name__=='__main__':
    for rad in(0,1.2,1.8):
        if not any(x[1]==rad for x in LC):continue
        r,D=fitall(rad);p=r.x;print('light from','own fit' if rad==0 else 'aperture %.1f'%rad,'flat half %.2f h, total half %.2f h'%tuple(p[:2]))
        for i,(s,d) in enumerate(zip(SS,D)):
            t,h,y,E,dt,sd=d;ue=np.unique(E);c=[]
            for e in ue:
                q=E==e
                if (abs(h[q])<2.5).sum()<(.6*5/24/dt) or h[q].min()>-2.5 or h[q].max()<2.5:continue
                def f(z):X=np.c_[1-z[0]*sm(h[q]-z[1],p[0],p[1],dt),h[q]];return y[q]-X@np.linalg.lstsq(X,y[q],rcond=None)[0]
                z=least_squares(f,[p[2+2*i],p[3+2*i]],loss='soft_l1',f_scale=sd*2).x;c.append((z[1]*60,z[0]))
            c=np.array(c);print('  sector %d middle %.1f depth %.4f late %+.2f min | single eclipses %d: mean %+.2f +- %.2f'%(s,t.mean(),p[2+2*i],p[3+2*i]*60,len(c),c[:,0].mean(),c[:,0].std(ddof=1)/np.sqrt(len(c))),c[:,0].round(1))
