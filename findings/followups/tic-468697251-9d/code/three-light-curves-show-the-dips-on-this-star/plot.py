"""Folded light around the predicted times in 30-minute steps: waves of the star taken out next to each dip"""
import numpy as np,dip as D
for src,sc in (('spoc',1),('qlp',1),('own',1/.62)):
    A=[]
    for s in D.S:
        z=D.load(src,s)
        if z is None: continue
        t,y,X=z; r=D.sector(src,s); m=D.mad(r[1])
        for c in r[0]:
            if not np.isfinite(D.depth(t,y,X,c)): continue
            k=np.abs(t-c)<.5; x=t[k]-c; o=np.abs(x)>.09; Z=X[k]-X[k].mean(0); Z=Z[:,Z.std(0)>1e-9]; M=np.c_[np.ones(len(x)),x,x**2,x**3,Z]; w=o.astype(float)
            for _ in range(8): b=np.linalg.lstsq(M*w[:,None],y[k]*w,rcond=1e-10)[0]; q=y[k]-M@b; w=o/np.sqrt(1+(q/2.5/D.mad(q[o]))**2)
            B=np.round(x*48).astype(int)
            for i in range(-20,21):
                j=B==i
                if j.any(): A.append((i/2,np.mean(q[j])*1e6*sc,1/m**2))
    A=np.array(A); open(f'p_{src}.csv','w').write('x,y\n'+''.join('%.1f,%.0f\n'%(h,np.average(A[A[:,0]==h,1],weights=A[A[:,0]==h,2])) for h in np.unique(A[:,0]))); print(src,[(float(h),int(np.average(A[A[:,0]==h,1],weights=A[A[:,0]==h,2]))) for h in np.unique(A[:,0]) if abs(h)<4])
x=np.arange(-10,10.01,.1); open('p_model.csv','w').write('x,y\n'+''.join('%.1f,%.0f\n'%(a,-741*D.trap(a/24)) for a in x))
