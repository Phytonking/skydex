"""Speed of the pair's centre in each spectrum (only a common shift of A and B free, all else held at the final fit), for the chart."""
from final import *
x=np.load('final.npy');c,a=solve(vel(x),T3);V=vel(x);W=outer(x,t);H=np.arange(-40,40.1,1.);o=[]
for j,(lw,Wt,Q,q) in enumerate(D):
    U=[a[2]*np.interp(lw-V[2][j]/C,*T3[2])*Wt]+[np.array([sum(a[k]*np.interp(lw-(V[k][j]-x[7]*W[j]+h)/C,*T3[k]) for k in(0,1)) for h in H])*Wt]
    u=U[1]+U[0];u=q-(u-(u@Q)@Q.T);c2=(u*u).sum(1)/SC;w=np.exp(-.5*(c2-c2.min()));m=w@H/w.sum();o.append((t[j],m,np.sqrt(w@(H-m)**2/w.sum()),x[7]*W[j]))
o=np.array(o);near=np.abs(W)>.5;far=~near
wm=lambda m:(np.sum(o[m,1]/o[m,2]**2)/np.sum(1/o[m,2]**2),np.sum(1/o[m,2]**2)**-.5)
print('visits near closest approach',near.sum(),[tuple(np.round(q,1)) for q in o[near]]);print('mean near %.1f+-%.1f'%wm(near),'far %.1f+-%.1f'%wm(far),'scatter of pulls far %.2f'%np.std(o[far,1]/o[far,2]-0),'median error',np.median(o[:,2]))
k=[]
for g in np.split(np.arange(len(o)),np.where(np.diff(o[:,0])>12)[0]+1):
    m=np.zeros(len(o),bool);m[g]=1;z=wm(m);k.append((o[g,0].mean(),z[0],z[1]))
    print('group %.0f n %d %.1f+-%.1f'%(o[g,0].mean(),len(g),*z))
k=np.array(k);yr=lambda d:2000+(d+2457000-2451545)/365.25;s=k[:,2]<4
np.savetxt('centre.csv',np.c_[yr(k[s,0]),k[s,1]],delimiter=',',fmt='%.3f',header='year,km_s',comments='');T=np.arange(-60,1890,8.);f=lambda K:np.savetxt('c_%s.csv'%K[0],np.c_[yr(T),K[1]*outer(x,T)],delimiter=',',fmt='%.3f',header='year,km_s',comments='')
f(('fit',x[7]));print('groups in chart',s.sum(),len(k))
f(('dark',3.6))
