"""Likely spin from the calcium level (Lovis 2011 scale for HARPS, Noyes 1984), H alpha as an extra number, and plot data"""
import numpy as np,spd as S,act as A
for s0 in (np.median(A.Ca),):
    for bv in (.70,.74,.78):
        sm=1.111*s0+.0153; cc=10**(1.13*bv**3-3.91*bv**2+2.84*bv-.47); R=1.34e-4*cc*sm-10**(-4.898+1.918*bv**2-2.893*bv**3); x=1-bv; tau=10**(1.362-.166*x+.025*x*x-5.323*x**3); y=np.log10(R*1e5); P=tau*10**(.324-.4*y-.283*y*y-1.325*y**3); print('calcium %.4f -> S %.3f, colour B-V %.2f: log R %.2f, expected spin %.0f days'%(s0,sm,bv,np.log10(R),P))
v,e=A.o('v'),A.o('e'); P1=S.cs(S.P1); X=np.c_[A.I,P1]; W2=S.cs(10.876); h=(A.Ha-np.median(A.Ha))/A.Ha.std(); ca=(A.Ca-np.median(A.Ca))/A.Ca.std(); b=(S.b-np.median(S.b))/S.b.std(); w=S.w/S.w.std(); Z=np.c_[h,ca,b,w]
for n,x in (('nothing',X),('H alpha',np.c_[X,h]),('all four activity numbers',np.c_[X,Z])):
    l0,_,z0=A.L(v,e,x); l1,s,z=A.L(v,e,np.c_[x,W2]); print('with %s: 10.876-d wave gains %.1f, K %.2f, inner K %.2f, extra noise %.2f'%(n,l1-l0,np.hypot(*z[-2:]),np.hypot(*z[2:4]),s))
l,s,z=A.L(v,e,np.c_[X,W2]); r=v-X@z[:5-1] ; ph=(S.t/10.876)%1; c,d=z[-2:]; T0=np.degrees(np.arctan2(d,c))/360; x=(ph-T0+.5)%1-.5
sv=lambda n,a:np.savetxt(n,np.array(a),delimiter=',',header='x,y',comments='',fmt='%.3f')
for k,n in ((0,'p_run1.csv'),(1,'p_run2.csv')):
    j=np.flatnonzero(A.g==k); q=j[np.argsort(x[j])]; m=10 if k==0 else 7; sv(n,[(x[i].mean(),np.average(r[i],weights=1/(e[i]**2+s*s))) for i in np.array_split(q,m)])
g=np.linspace(-.5,.5,41); sv('p_model.csv',np.c_[g,np.hypot(c,d)*np.cos(2*np.pi*g)])
