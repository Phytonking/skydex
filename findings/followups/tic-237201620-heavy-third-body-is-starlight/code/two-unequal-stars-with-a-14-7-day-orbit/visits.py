"""Speeds of the two stars in each single spectrum (line strengths and the eclipsing pair held at the joint fit), and the folded curves for the chart."""
from joint import *
x=np.load('joint.npy');T0=TT();c,a,_,_=solve(vel(x),T0,True);V0=vel(x);P,ec,es,L=x[:4]
def phs(tt):return ((tt-L)/P)%1
G=np.arange(-130,131,3.);o=[]
for j,(lw,W,Q,q) in enumerate(D):
    y=q-sum(a[k]*(lambda u:u-Q@(Q.T@u))(np.interp(lw-V0[k][j]/C,*T0[k])*W) for k in(2,3));g=x[9]+x[6]*wv[j]
    U=[a[k]*np.array([np.interp(lw-(v+g)/C,*T0[k])*W for v in G]) for k in(0,1)];U=[u-(u@Q)@Q.T for u in U]
    c2=(y@y-2*(U[0]@y)[:,None]-2*(U[1]@y)[None]+(U[0]**2).sum(1)[:,None]+(U[1]**2).sum(1)[None]+2*U[0]@U[1].T)/SC0
    w=np.exp(-.5*(c2-c2.min()));A,B=w.sum(1)/w.sum(),w.sum(0)/w.sum();mA,mB=A@G,B@G;o.append((t[j],phs(t[j]),mA,np.sqrt(A@(G-mA)**2),mB,np.sqrt(B@(G-mB)**2),V0[0][j]-g,V0[1][j]-g))
o=np.array(o);print(np.round(o,2).tolist()[:6]);print('pulls A %.2f B %.2f'%(np.std((o[:,2]-o[:,6])/o[:,3]),np.std((o[:,4]-o[:,7])/o[:,5])),'median errors',np.median(o[:,3]),np.median(o[:,5]))
ga=o[:,3]<25;gb=o[:,5]<15;print('kept for chart',ga.sum(),gb.sum())
e=np.hypot(ec,es);w=np.arctan2(es,ec);tp=L+P*(w-np.pi/2)/(2*np.pi);f=np.linspace(0,1,101);I=kep(L+f*P,P,e,w,tp,1.)-e*np.cos(w)
S=lambda n,X:np.savetxt(n,np.c_[X],delimiter=',',fmt='%.3f',header='phase,km_s',comments='')
S('bright.csv',o[gb][:,[1,4]]);S('faint.csv',o[ga][:,[1,2]]);S('bright_orbit.csv',np.c_[f,-x[5]*I]);S('faint_orbit.csv',np.c_[f,x[4]*I]);np.savetxt('speeds.csv',np.c_[o[:,0],o[:,1],o[:,4],o[:,5],o[:,2],o[:,3]],delimiter=',',fmt='%.4f',header='BTJD,phase,bright_km_s,err,faint_km_s,err',comments='')
# fainter star: too weak in one spectrum, so shift of its lines from the orbit in 7 groups of 5 spectra with neighbouring phase (other stars held)
i=np.argsort(o[:,1]);g5=np.array_split(i,7);r=[];H=np.arange(-80,81,2.)
for g in g5:
    for lab,k in(('faint',0),('bright',1)):
        c2=[]
        for d in H:
            V=[v.copy() for v in V0];V[k][g]+=d;z=0
            for j in g:
                lw,W,Q,q=D[j];u=sum(a[m]*np.interp(lw-V[m][j]/C,*T0[m]) for m in range(4))*W;u=q-u+Q@(Q.T@u);z+=u@u
            c2.append(z/SC0)
        c2=np.array(c2);w=np.exp(-.5*(c2-c2.min()));m=(w@H)/w.sum();s=np.sqrt(w@(H-m)**2/w.sum());p=o[g,1].mean();r.append((lab,round(p,3),round(m,1),round(s,1),round(m+np.interp(p,f,(x[4] if k==0 else -x[5])*I),1)))
print(*r,sep='\n');S('faint.csv',np.array([(q[1],q[4]) for q in r if q[0]=='faint']))
