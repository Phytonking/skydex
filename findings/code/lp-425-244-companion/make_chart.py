import sys,csv,numpy as np; sys.path[:0]=['lib','wob','hvy','orp']; import v as V; O=V.O
d=V.D0; s=np.hypot(d['s'],V.Z['fl']); A=np.load('orp/lp425_joint.npy'); b=A[A[:,0].argmax()]; P,e,T=b[1:4]
M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); c=V.rob(M,d['y'],s)[0]; l,r1=V.rob(O.base(d,1),d['y'],s); m=M@c-O.base(d,1)@l
w=csv.writer(open('orp/chart.csv','w')); w.writerow(['group','year','shift_mas'])
for g,v in(('Gaia visits',r1),('Orbit model',m)):
    for t,y in zip(d['t'],v): w.writerow([g,round(t+2017.5,3),round(float(y),2)])
print('best',P,e,T+2017.5,b[4],b[5],b[-1],'rms straight',np.sqrt(np.mean(r1**2)),'orbit',np.sqrt(np.mean((r1-m)**2)),'range',np.ptp(r1)); 
k=A[:,1]; print('corr P m2'); 
for lo,hi in((15,18),(18,22),(22,30),(30,60)): q=(k>=lo)&(k<hi); print(lo,hi,q.mean().round(2),np.percentile(A[q,-1],[16,50,84]).round(3))
# predicted place of the companion, early 2027: position angle
def rel(t):
    o=[]
    for a in A[::20]:
        H=dict(t=np.array([t-2017.5]*2),psi=np.array([np.pi/2,0]),f=np.zeros(2),y=np.zeros(2)); Mx=np.hstack([O.base(d,1),O.orbit_cols(d,*a[1:4])]); cc=V.rob(Mx,d['y'],s)[0]; x=-(O.orbit_cols(H,*a[1:4])@cc[-4:]); tot=np.hypot(*x)*(V.MS+a[-1])/a[-1]; o.append((tot,np.degrees(np.arctan2(*x))%360))
    return np.array(o)
z=rel(2027.1); print('sep mas',np.percentile(z[:,0],[2.5,16,50,84,97.5]).round(0)); th=np.radians(z[:,1]); m0=np.degrees(np.arctan2(np.sin(th).mean(),np.cos(th).mean()))%360; dd=(z[:,1]-m0+180)%360-180; print('PA',m0,np.percentile(dd,[2.5,16,50,84,97.5]).round(0))
