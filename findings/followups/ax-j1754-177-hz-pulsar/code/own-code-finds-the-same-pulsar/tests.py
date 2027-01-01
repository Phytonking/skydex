"""Tests of the pulse at the best point of our own search: energy, detector columns, halves, clock, pieces of time, harmonics, made-up orbits"""
import sys,numpy as np, ev
from scipy.optimize import minimize
from coh import z2,refine,search,BE
n=sys.argv[1]; E={'igr':(500,2500),'axj':(500,5000)}[n]; b=np.load(f'd/best_{n}.npy'); t,x,p,pt,c,T=ev.load(n,all=True); t0=b[5]
z=lambda s,q=b:z2(s,q[1],q[2],q[3],q[4],t0); on=np.abs(x-c)<=4; e=(p>=500)&(p<5000); a=lambda Z,N:100*np.sqrt(max(Z-2,0)*2/N)
print(n,'star on column',c,'| all photons, all energies 0.5-5 keV: Z2 %.1f'%z(t[on&e]))
k=on&(p>=E[0])&(p<E[1]); r=refine(t[k],(0,b[2],b[3],b[4],0,b[1]),t0); N=k.sum(); span=t[-1]-t[0]
# errors: 2 times the drop of Z2 by 1 from the curvature
def cov(s,r):
    f=lambda q:z2(s,r[1]+q[0]/span,r[2]*(1+q[1]*r[2]/span),r[3]+q[2],r[4]+q[3],t0); h=.03; I=np.eye(4)*h; H=np.array([[(f(I[i]+I[j])-f(I[i]-I[j])-f(I[j]-I[i])+f(-I[i]-I[j]))/4/h/h for j in range(4)] for i in range(4)]); C=np.linalg.inv(-H/2); return np.sqrt(np.diag(C)*1.)*[1/span,r[2]**2/span,1,1]
er=cov(t[k],r); tasc=-(r[4]%(2*np.pi))/2/np.pi*r[2]; mjd=lambda s:50814+s/86400
mid=t0+span/2
print('their energy range, our columns: %d photons, Z2 %.1f | f %.7f +- %.7f Hz, P %.2f +- %.2f s, size %.3f +- %.3f light-ms, one node at MJD %.5f +- %.5f TDB'%(N,r[0],r[1],er[0],r[2],er[1],r[3]/2/np.pi/r[1]*1e3,er[2]/2/np.pi/r[1]*1e3,mjd(t0+tasc+r[2]),er[3]/2/np.pi*r[2]/86400),'| swing of all photons %.1f%%'%a(r[0],N)); q=np.r_[r,t0]; np.save(f'd/fine_{n}.npy',np.r_[q,er])
print('by energy (keV):',' | '.join('%.1f-%.1f: %d, Z2 %.1f, %.1f%%'%(l/1e3,h/1e3,w.sum(),z(t[w],q),a(z(t[w],q),w.sum())) for l,h in ((300,1000),(1000,1500),(1500,2000),(2000,2500),(2500,5000),(5000,10000)) for w in [on&(p>=l)&(p<h)]))
ee=(p>=E[0])&(p<E[1]); print('by distance from the star (columns):',' | '.join('%d-%d: %d, Z2 %.1f'%(l,h,w.sum(),z(t[w],q)) for l,h in ((0,1),(2,3),(4,6),(7,11),(12,40)) for w in [ee&(np.abs(x-c)>=l)&(np.abs(x-c)<=h)]))
print('one-pixel events Z2 %.1f, two-pixel %.1f'%(z(t[k&(pt==0)],q),z(t[k&(pt>0)],q)))
print('harmonics 1/2, 2, 3:',' '.join('%.1f'%z2(t[k],m*q[1],q[2],m*q[3],q[4],t0) for m in (.5,2,3)))
# clock: same orbit, free frequency within 0.03 Hz, with parts of the correction left out
for lab,pa in (('spacecraft clock as it is',(0,0,0)),('only the Earth taken off',(1,0,1)),('only the telescope around the Earth taken off',(0,1,0))):
    s=(T+ev.delay(n,T,pa))[k]; y=s-t0; ph=-2*np.pi*((q[1]*y)%1)+q[3]*np.sin(2*np.pi*y/q[2]+q[4]); j=((y-y.min())//4).astype(int); am=np.bincount(j,np.cos(ph))+1j*np.bincount(j,np.sin(ph)); NN=2**16; fr=np.fft.fftfreq(NN,4.); Z=(np.abs(np.fft.fft(am,NN))**2*2/len(s))[np.abs(fr)<.03].max(); print('   %s: Z2 %.1f at the best of %d frequencies'%(lab,Z,.06*NN*4))
s=t[k]; h=s<t0+span/2
for lab,u,v in (('first half -> second',s[h],s[~h]),('second half -> first',s[~h],s[h])):
    rr=refine(u,(0,q[2],q[3],q[4],0,q[1]),t0); print('%s: fit Z2 %.1f (P %.1f s), other half with nothing fitted Z2 %.1f'%(lab,rr[0],rr[2],z2(v,*rr[1:],t0)),end=' | ')
print()
m=16; j=((s-t0)/span*m).astype(int).clip(0,m-1); y=s-t0; ph=2*np.pi*((q[1]*y)%1)-q[3]*np.sin(2*np.pi*y/q[2]+q[4]); A=np.array([np.exp(1j*ph[j==i]).sum()/np.sqrt((j==i).sum()/2) for i in range(m)]); g=np.angle(A*np.conj(A.sum()/abs(A.sum()))); print('phase in 16 pieces: chi2 %.1f for 11; swing in each (%%): %s'%((g**2*np.abs(A)**2).sum(),' '.join('%.1f'%a(abs(A[i])**2+0,(j==i).sum()) for i in range(m))))
# delay around the orbit, for the plot
o=((y/q[2]+q[4]/2/np.pi)%1); p0=2*np.pi*((q[1]*y)%1); al=np.angle(A.sum()); import csv; w=csv.writer(open(f'p_{n}.csv','w'),lineterminator='\n'); w.writerow(['phase','delay_ms']); c2=0
for i in range(16):
    u=(o*16).astype(int)==i; an=np.exp(1j*(p0[u]-al)).sum(); mo=q[3]*np.sin(2*np.pi*(i+.5)/16); d=(np.angle(an*np.exp(-1j*mo))+mo); c2+=((d-mo)/np.sqrt(u.sum()/2)*abs(an)/1*1)**2*1 if 0 else ((d-mo)*abs(an)/np.sqrt(u.sum()/2))**2; w.writerow(['%.4f'%((i+.5)/16),'%.3f'%(d/2/np.pi/q[1]*1e3)])
print('delay round the orbit: chi2 %.1f for 16 points'%c2); w=csv.writer(open(f'm_{n}.csv','w'),lineterminator='\n'); w.writerow(['phase','delay_ms']); [w.writerow(['%.3f'%v,'%.3f'%(q[3]*np.sin(2*np.pi*v)/2/np.pi/q[1]*1e3)]) for v in np.linspace(0,1,49)]
R=np.random.default_rng(3); print('same frequency, 300 made-up orbits with the wrong period or phase: highest Z2 %.1f'%max(z2(s,q[1],q[2]*np.exp(R.choice([-1,1])*R.uniform(.05,1)),q[3],R.uniform(0,2*np.pi),t0) for _ in range(300)))
