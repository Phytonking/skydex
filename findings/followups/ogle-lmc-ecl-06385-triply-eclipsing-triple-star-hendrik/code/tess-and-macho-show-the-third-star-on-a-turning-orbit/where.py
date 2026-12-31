"""Where in the TESS image is light lost during each dip? Depth fitted in every pixel with the trends of pixels at least 3.5 away from the star; then the centre of a star image fitted to the depth map"""
import glob,numpy as np,dif as D
from multiprocessing import Pool
EV=[(1,8347.45,.45),(4,8427.25,.3),(7,8492.0,.25),(10,8573.3,.3),(12,8635.25,.2),(28,9064.2,.2),(33,9207.3,.3),(36,9287.9,.5),(38,9352.05,.4),(67,10141.5,.2),(88,10715.4,1.2),(96,10927.7,.2)]
def one(a):
    s,E,h=a; t,F,x,y=D.cut(glob.glob(f'd/tc_{s}/*.fits')[0]); b=np.floor(t*8).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); C=np.array([F[i==j].mean(0) for j in range(len(u))]); T=np.bincount(i,t)/n; k=n>=.5*np.median(n); C,T=C[k],T[k]; m=np.median(C,0); bg=np.median(C.reshape(len(C),-1)[:,m.ravel()<np.percentile(m,30)],1); g=np.abs(bg-np.median(bg)); k=(g<5*1.4826*np.median(g)+5)&(np.abs(T-E)<9); C,T=C[k],T[k]
    Yy,Xx=np.mgrid[:15,:15]; R=np.hypot(Xx-x,Yy-y); out=C[:,(R>=3.5)]; out=out[:,out.std(0)>0]; md=np.median(out,0); out=out[:,md<np.percentile(md,98)]; out=out-out.mean(0); U=np.linalg.svd(out/np.maximum(np.median(np.abs(out),0),.1),full_matrices=False)[0][:,:8]; q=np.abs(T-E)<=h+.05; gap=np.r_[0,np.cumsum(np.diff(T)>.7)]; L=[]
    for j in np.unique(gap): z=gap==j; L+=[z*1.,z*(T-T[z].mean())]
    A=np.c_[np.array(L).T,U,-(q*1.)]; w=R<3; d=np.zeros((15,15)); er=np.zeros((15,15))
    for r,c in np.argwhere(w): co,*_=np.linalg.lstsq(A,C[:,r,c],rcond=1e-9); d[r,c]=co[-1]; er[r,c]=np.std(C[:,r,c]-A@co)
    P=[]
    for px in np.arange(x-2.5,x+2.51,.125):
        for py in np.arange(y-2.5,y+2.51,.125):
            M=np.c_[D.psf(px,py)[w],np.ones(w.sum())]/er[w][:,None]; c,rs=np.linalg.lstsq(M,d[w]/er[w],rcond=None)[:2]; P.append((rs[0] if c[0]>0 else 9e9,px-x,py-y,c[0]))
    return s,min(P),q.sum()
if __name__=='__main__':
    with Pool(9) as p: Z=p.map(one,EV)
    for s,P,n in Z: print('S%02d centre of the lost light %.2f px from the star (%+.2f, %+.2f), %.1f e/s, %d points'%(s,np.hypot(P[1],P[2]),P[1],P[2],P[3],n))
    print('mean offset %.2f, %.2f px'%(np.mean([P[1] for _,P,_ in Z]),np.mean([P[2] for _,P,_ in Z])))
