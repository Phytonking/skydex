"""Does the drift sit in both stars? Each star gets its own straight drift and own middle speed. Then shuffles of the visits' leftovers, and the line-up of closest approach with the brightening seen by TESS."""
from drift import *
x,c,r0,Q,s=fit(D,1);
def f(z):
    a,_=mod(np.r_[z[:6],z[6],z[7]],Q[:,0],1);_,b=mod(np.r_[z[:6],z[8],z[9]],Q[:,0],1);return np.r_[(Q[:,1]-a)/np.hypot(Q[:,2],1.8),(Q[:,3]-b)/np.hypot(Q[:,4],1.8)]
r=least_squares(f,np.r_[x[:6],x[6],x[7],x[6],x[7]],x_scale=np.r_[1e-3,.1,.05,.05,3,3,3,3,3,3]);e=np.linalg.inv(r.jac.T@r.jac).diagonal()**.5
print('drift of star 1 alone %.2f +- %.2f, star 2 alone %.2f +- %.2f km/s per 1000 days; middle speeds %.2f +- %.2f and %.2f +- %.2f'%(r.x[7],e[7],r.x[9],e[9],r.x[6],e[6],r.x[8],e[8]))
def both(jit):x,c,rr,Q,s=fit(D,1,jit);e=np.linalg.inv(rr.jac.T@rr.jac).diagonal()**.5;return x,c,e
x,c,e=both(1.8);M=1.036149e-7*x[0]*(x[4]+x[5])**2*(1-x[2]**2-x[3]**2)**1.5;print('with 1.8 km/s added scatter: chi2 %.1f'%c,line(x),'errors',np.round(e,4),'| masses x sin^3 i %.3f %.3f'%(M*x[5],M*x[4]),'axis x sin i %.2f suns'%((x[4]+x[5])*x[0]*86400*(1-x[2]**2-x[3]**2)**.5/2/np.pi/695700));np.save('x1.npy',x)
c0=fit(D,0,1.8)[1];print('without drift %.1f'%c0);
g=np.random.default_rng(3);x0=fit(D,0,1.8)[0];H=[]
for k in range(300):
    E=D.copy();R=Q.copy();a,b=mod(x0,Q[:,0],0);j=g.permutation(n);E[:,1]=a+(Q[j,1]-a[j]);E[:,3]=b+(Q[j,3]-b[j]);E[:,2]=Q[j,2];E[:,4]=Q[j,4];H.append(fit(E,0,1.8,x0)[1]-fit(E,1,1.8,np.r_[x0,0.])[1])
print('gain of the drift %.1f; shuffled visits: highest of 300 %.1f'%(c0-c,max(H)))
t=x[1]+np.round((T0-x[1])/x[0])*x[0];print('closest approach at eclipse phase %.3f (finding: brightening centred near -0.107)'%(((t-T0)/P0+.5)%1-.5))
for k,nm in((1,'star 1'),(3,'star 2')):pass
o=[(u,(a+b)/2) for u,a,b in zip(Q[:,0],*[q-m for q,m in((Q[:,1],mod(np.r_[x[:6],0,0],Q[:,0],1)[0]),(Q[:,3],mod(np.r_[x[:6],0,0],Q[:,0],1)[1]))])]
open('c_mean.csv','w').write('year,speed\n'+''.join('%.3f,%.2f\n'%(2014.9993+(u+2457000-2457023.5)/365.25,v) for u,v in o))
open('c_line.csv','w').write('year,speed\n'+''.join('%.3f,%.2f\n'%(2014.9993+(u+2457000-2457023.5)/365.25,x[6]+x[7]*(u-950)/1000) for u in np.linspace(0,1880,30)))
