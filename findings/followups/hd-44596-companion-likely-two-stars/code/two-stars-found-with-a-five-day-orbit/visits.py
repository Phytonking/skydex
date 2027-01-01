"""Speed of each star of the pair at each visit, measured visit by visit over -170 to +170 km/s (the other two stars held at the model), against the inner orbit."""
import csv
from fast import *
O=load();D=prep(O);t=np.array([o[0] for o in O]);P0=np.load('p0.npy');S=Spec(D,t);_,f,_=chi(P0,S,True);va,vb,vc=speeds(P0,t)
y=np.zeros(N)
for j,(lw,W,Q,q) in enumerate(S.D):
    u=(f[0]*np.interp(lw-vb[j]/C,*TA)+f[1]*np.interp(lw-vc[j]/C,*TB))*W;u-=Q@(Q.T@u);i,a,c=S.R[j];r=q-u;y+=np.bincount(i,a*r,N)+np.bincount(i+1,c*r,N)
A=cho_solve(S.L,y);cm=(vb*P0[6]+vc*P0[5])/(P0[5]+P0[6]);e,w=np.hypot(P0[8],P0[9]),np.arctan2(P0[9],P0[8]);T0=P0[7];ph=((t-T0)/P0[4])%1;G=np.arange(-170,171,2.)
h=[open(x,'w') for x in('c_a.csv','c_b.csv','c_ma.csv','c_mb.csv')]
for x in h:x.write('phase,speed\n')
R=[[],[]]
for j,(lw,W,Q,q) in enumerate(S.D):
    pr=lambda u:u*W-Q@(Q.T@(u*W));base=q-pr(np.interp(lw-va[j]/C,G2,A));ma,mb=f[0]*pr(np.interp(lw-vb[j]/C,*TA)),f[1]*pr(np.interp(lw-vc[j]/C,*TB))
    for k,(oth,sh,Tm,v) in enumerate(((mb,f[0],TA,vb),(ma,f[1],TB,vc))):
        r=base-oth;x=np.array([np.sum((r-sh*pr(np.interp(lw-(cm[j]+g)/C,*Tm)))**2) for g in G])/SC;i=x.argmin();R[k].append((ph[j],G[i],v[j]-cm[j]));h[k].write(f'{ph[j]:.4f},{G[i]:.1f}\n')
for s in np.linspace(0,1,61):
    x=kep(np.array([T0+s*P0[4]]),P0[4],e,w,T0+w/2/np.pi*P0[4],1.)[0];h[2].write(f'{s:.4f},{P0[5]*x:.2f}\n');h[3].write(f'{s:.4f},{-P0[6]*x:.2f}\n')
for n,r in zip(('bright','faint'),R):
    r=np.array(r);d=r[:,1]-r[:,2];print(n,'visits',len(d),'typical miss %.1f km/s'%(1.4826*np.median(abs(d))),'within 25 km/s:',(abs(d)<25).sum(),'by luck expected %.0f'%(len(d)*52/342))
