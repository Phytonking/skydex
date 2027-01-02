"""Do the eclipses bend as the drift foretells? Times of both kinds on one clock with an added bend; and the place of the second eclipse measured in several ways."""
import pickle,numpy as np
import ecl
R=pickle.load(open('ecl.pkl','rb'));k=np.array([r[1] for r in R]);t=np.array([r[3] for r in R]);y=np.array([r[4] for r in R]);e=np.array([r[5] for r in R]);x=np.load('x1.npy')
u=(t-3200)/1000
def f(A,y,e):W=1/e;z=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0];C=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]));c=(((y-A@z)*W)**2).sum();return z,C.diagonal()**.5*max(1,c/(len(y)-A.shape[1]))**.5,c
fore=.5*x[7]/1000/86400*(86400*1000)**2/299792.458/60
for nm,m in(('main only',k==0),('second only',k==1),('both',k>=0)):
    A=np.c_[k==0,k==1,u,u*u][m].astype(float);A=A[:,np.abs(A).sum(0)>0];z,s,c=f(A,y[m],e[m]);z0,_,c0=f(A[:,:-1],y[m],e[m]);print('%s: bend %.1f +- %.1f min per (1000 d)^2, foretold by a steady drift %.1f | chi2 %.1f, without bend %.1f (%d times)'%(nm,z[-1],s[-1],fore,c,c0,m.sum()))
A=np.c_[k==0,k==1,u].astype(float);z,s,c=f(A,y,e);print('clock: main %.5f, period %.6f +- %.6f d; second eclipse at phase %.5f +- %.5f'%(3237.26931+z[0]/1440+z[2]*.03726931/1440,14.350940*(1+z[2]/1000/1440),14.35094*s[2]/1440e3,.75797+(z[1]-z[0])/1440/14.35094,np.hypot(s[0],s[1])/1440/14.35094))
C=ecl.cut();
for W in(.2,.28,.42):
    for deg in(1,2):
        o=[]
        for kk in(0,1):
            X=np.concatenate([q[4] for q in C if q[1]==kk]);Y=[]
            for q in C:
                if q[1]==kk:
                    m=(abs(q[4])>.16)&(abs(q[4])<max(W,.24));Y.append(q[5]-np.polyval(np.polyfit(q[4][m],q[5][m],deg),q[4]))
            Y=np.concatenate(Y);g=np.arange(-.03,.0301,.0005);v=[]
            b=np.linspace(-.2,.2,81)
            for d in g:
                i=np.digitize(X-d,b);p=np.array([np.median(Y[i==j]) for j in range(1,81)]);v.append(((p-p[::-1])**2).sum())
            o.append(g[np.argmin(v)]*1440)
        print('mirror test, edges to %.2f d, degree %d: main %+.1f, second %+.1f min -> phase %.5f'%(max(W,.24),deg,*o,.75797+(o[1]-o[0])/1440/14.35094))
