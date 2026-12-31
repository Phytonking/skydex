"""All dips in TESS, any date: box widths .3-2.2 d on the 3-hour light; same search on 8 empty spots per sector"""
import glob,re,numpy as np,dif as D
from multiprocessing import Pool
import dif2 as Q
WD=(.35,.6,1.,1.6,2.4)
def prep(f,plant=None):
    """returns sector, T, list of (light, trend columns, weights) for target + 8 spots"""
    s=int(re.search(r'tc_(\d+)',f)[1]); t,F,x,y=D.cut(f)
    if len(t)<200: return None
    if plant: F=F-(np.asarray(plant(t))[:,None,None]*D.psf(x,y))
    b=np.floor(t*8).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); C=np.array([F[i==j].mean(0) for j in range(len(u))]); T=np.bincount(i,t)/n; k=n>=.5*np.median(n); C,T=C[k],T[k]
    m=np.median(C,0); bg=np.median(C.reshape(len(C),-1)[:,m.ravel()<np.percentile(m,30)],1); g=bg-np.median(bg); k=np.abs(g)<5*1.4826*np.median(np.abs(g))+5; C,T=C[k],T[k]
    if len(T)<60: return None
    Yy,Xx=np.mgrid[:15,:15]; gap=np.r_[0,np.cumsum(np.diff(T)>.7)]; L=[]
    for j in np.unique(gap):
        q=gap==j
        if q.sum()>7: L+= [q*1.,q*(T-T[q].mean())]
    keep=np.isin(gap,[j for j in np.unique(gap) if (gap==j).sum()>7]); L=np.array(L).T[keep] if len(L)<=12 else np.c_[np.ones(len(T)),T-T.mean()][keep]; C,T=C[keep],T[keep]; o=[]
    for a in [None]+list(np.arange(8)*np.pi/4):
        px,py=(x,y) if a is None else (x+3.3*np.cos(a),y+3.3*np.sin(a)); P=D.psf(px,py); w=np.where(np.hypot(Xx-px,Yy-py)<1.8,P,0); w/=(w*P).sum(); Y=(C*w).sum((1,2)); out=C[:,np.hypot(Xx-px,Yy-py)>=3]; out=out[:,out.std(0)>0]; md=np.median(out,0); out=out[:,md<np.percentile(md,98)]; out=out-out.mean(0); U=np.linalg.svd(out/np.maximum(np.median(np.abs(out),0),.1),full_matrices=False)[0][:,:8]; A=np.c_[L,U]; ww=np.ones(len(T))
        for _ in range(5): c=np.linalg.lstsq(A*ww[:,None],Y*ww,rcond=1e-9)[0]; r=Y-A@c; q=1.4826*np.median(np.abs(r)); ww=1/np.sqrt(1+(r/2/q)**2)
        o.append((Y,A,ww,r,q))
    return s,T,o
def boxes(T,Y,A,ww,sd):
    B=A*ww[:,None]; q,_=np.linalg.qr(B); z=Y*ww; z=z-q@(q.T@z); R=[]
    for W in WD:
        for g in np.arange(T[0],T[-1],.125):
            k=np.abs(T-g)<W/2+1e-6
            if k.sum()<max(2,.7*W*8): continue
            m=-(k*1.)*ww; m=m-q@(q.T@m); d=m@m
            if d<.15*(k*ww**2).sum(): continue
            R.append((g,W,(m@z)/d,(m@z)/d**.5/sd))
    return np.array(R)
def run(f):
    p=prep(f)
    if p is None: return None
    s,T,o=p; return s,T,[(boxes(T,Y,A,w,sd),sd,r) for Y,A,w,r,sd in o]
if __name__=='__main__':
    with Pool(9) as p: Z=sorted([r for r in p.map(run,sorted(glob.glob('d/tc_*/*.fits')),chunksize=1) if r],key=lambda r:r[0])
    np.save('d/srch.npy',np.array([(r[0],r[1],r[2][0][0],r[2][0][1]) for r in Z],dtype=object)); al=[]
    for s,T,o in Z:
        sd=o[0][1]
        if not .2<sd<1.4: print('S%02d unused, noise %.2f'%(s,sd)); continue
        top=[(b[b[:,3].argmax()]) for b,_,_ in o if len(b)]; ph=[]
        for c,l in ((0,'A'),(74,'B')): e=((top[0][0]-9924.2-c+71.65)%143.3)-71.65; ph.append('%s%+.1f'%(l,e))
        bad=np.sort([x[3] for x in top[1:]]); al.append((s,*top[0],bad.max()))
        print('S%02d %.0f-%.0f noise %.2f target: %.3f width %.2f depth %.1f e/s score %.1f [%s] | spots %s'%(s,T[0],T[-1],sd,*top[0],' '.join(ph),np.round(bad[-3:],1)))
