"""Find the strongest pulsations, then the arrival delay of each in every half sector."""
import numpy as np
D=np.load('lc.npy');t,y,s=D.T[:3];T0=2400.;DT=10/1440
n=2**20;i=np.round((t-t[0])/DT).astype(int);fr=np.fft.rfftfreq(n,DT)
def spec(r):g=np.zeros(n);g[i]=r;return 2*abs(np.fft.rfft(g))/len(t)
F=[];r=y.copy()
def lin(F,idx=slice(None),x=None):
    p=2*np.pi*np.outer((t[idx]-T0) if x is None else x,F);return np.hstack([np.cos(p),np.sin(p)])
def refine(r,f):   # local fine scan
    for w,k in((4e-4,41),(4e-5,41),(4e-6,21)):
        g=f+np.linspace(-w,w,k);P=[abs(np.exp(-2j*np.pi*q*(t-T0))@r) for q in g];f=g[int(np.argmax(P))]
    return f
m=(fr>3)&(fr<71)
for _ in range(20):
    a=spec(r)*m
    for f in F:a[abs(fr-f)<.03]=0
    k=int(np.argmax(a));f=refine(r,fr[k]);F.append(f)
    # remove it and its slow changes: free amplitude and phase in each sector
    for q in np.unique(s):
        j=np.where(s==q)[0];A=lin([f],j);r[j]-=A@np.linalg.lstsq(A,r[j],rcond=None)[0]
F=np.array(F);S=[]
for q in np.unique(s):
    j=np.where(s==q)[0];tt=t[j];c=tt[0]+(np.ptp(tt))/2
    for h in(tt<c,tt>=c):
        if h.sum()>400:S.append(j[h])
TM=np.array([t[j].mean() for j in S]);PH=[];AM=[];EP=[]
for j in S:
    A=lin(F,j);c,_,_,_=np.linalg.lstsq(A,y[j],rcond=None);e=(y[j]-A@c).std();N=len(F);C=e*np.sqrt(np.diag(np.linalg.inv(A.T@A)));a=np.hypot(c[:N],c[N:]);AM.append(a);PH.append(np.arctan2(-c[N:],c[:N]));EP.append((C[:N]+C[N:])/2/a)
PH,AM,EP=map(np.array,(PH,AM,EP));np.savez('ph.npz',F=F,TM=TM,PH=PH,AM=AM,EP=EP)
for k in range(len(F)):
    p=np.unwrap(PH[:,k]);c=np.polyfit(TM-T0,p,1,w=1/EP[:,k]);print('%.5f /d amp %.0f ppm (%.0f) err %.1f s | phase scatter %.1f s'%(F[k],1e6*np.median(AM[:,k]),1e6*AM[:,k].std(),np.median(EP[:,k])/(2*np.pi*F[k])*86400,(p-np.polyval(c,TM-T0)).std()/(2*np.pi*F[k])*86400))
print('left over %.0f ppm'%(1e6*r.std()),len(S))
