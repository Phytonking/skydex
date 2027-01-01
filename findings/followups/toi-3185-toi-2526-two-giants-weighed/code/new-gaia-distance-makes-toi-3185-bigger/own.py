"""Own speeds from the HARPS spectra: each 40-Angstrom piece against the mean spectrum (shift + level, slope, curve), then a robust mean; blue and red apart"""
import csv,numpy as np
from astropy.io import fits
from multiprocessing import Pool
from cfg import C as Q,S as NS
c=299792458.; R=[r for r in csv.DictReader(open('entry/spectra.csv')) if r['usable']=='1' and r['tic']==Q['tic']]; G=np.arange(np.log(4000),np.log(6865),800/c); CH=[(a,a+40) for a in range(4010,6840,40) if not(5300<a+40 and a<5340) and not(6270<a+40 and a<6330) and not(6465<a+40 and a<6590)]; lam=np.exp(G)
def load(r):
    d=fits.open(f"d/h/{r['file']}.fits")[1].data; w=np.ravel(d['WAVE']).astype(float); f=np.ravel(d['FLUX']).astype(float); y=np.interp(G,np.log(w),f); return (y/np.median(y)).astype(np.float32)
def init(): global F,TT,DT; z=np.load(f'd/F{NS}.npy',mmap_mode='r'); F=z; TT=np.load(f'd/T{NS}.npy'); DT=np.gradient(TT,G)/c
def meas(i):
    y=F[i].astype(float); o=[]
    for a,b in CH:
        k=(lam>=a)&(lam<b); x=np.linspace(-1,1,k.sum()); T=TT[k]; X=np.c_[T,T*x,T*x*x,-DT[k]]; w=1/np.sqrt(np.maximum(T,.02)); q=np.ones(len(x)); 
        for _ in range(3): W=w*q; z=np.linalg.lstsq(X*W[:,None],y[k]*W,rcond=None)[0]; r=(y[k]-X@z)*w; s=1.4826*np.median(np.abs(r)); q=(np.abs(r)<4*s).astype(float)
        C=np.linalg.inv((X*W[:,None]).T@(X*W[:,None])); o.append((z[3]/z[0],s*np.sqrt(C[3,3])/z[0]))
    return o
if __name__=='__main__':
    with Pool(9) as p: Z=np.array(p.map(load,R)); 
    np.save(f'd/F{NS}.npy',Z); sh=np.zeros(len(R))
    for it in range(2):
        S=np.zeros_like(Z,dtype=np.float32)
        for i in range(len(R)):
            y=np.interp(G,G-sh[i]/c,Z[i]); q=np.convolve(y[::50],np.ones(41)/41,'same'); S[i]=y/np.interp(np.arange(len(G)),np.arange(len(q))*50,q)
        m=np.median(S,0); lev=np.median([np.interp(np.arange(len(G)),np.arange(len(G[::50]))*50,np.convolve(z[::50],np.ones(41)/41,'same')) for z in Z[::8]],0); np.save(f'd/T{NS}.npy',m*lev)
        with Pool(9,initializer=init) as p: M=np.array(p.map(meas,range(len(R)),chunksize=2))
        v,e=M[:,:,0],M[:,:,1]; v=v-np.median(v,0); lm=np.array([a+20 for a,_ in CH]); sc=np.array([1.4826*np.median(np.abs(v[:,j]-np.median(v,1))) for j in range(len(CH))]); w=1/(e**2+np.maximum(sc**2-np.median(e,0)**2,0)); w[:,sc>4*np.median(sc)]=0
        def mean(k): q=w[:,k].copy(); return [np.average(v[:,k],axis=1,weights=q),1/np.sqrt(q.sum(1))]
        al=mean(np.ones(len(lm),bool)); sh=-al[0]*0+ (al[0] if it==0 else sh); print('round',it,'pieces used',int((w.sum(0)>0).sum()),'median error %.2f m/s, scatter %.2f'%(np.median(al[1]),al[0].std()))
    bl=mean(lm<4900); rd=mean(lm>=5500); md=mean((lm>=4900)&(lm<5500)); ww=csv.writer(open(f'own{NS}.csv','w'),lineterminator='\n'); ww.writerow('bjd,v,e,blue,eb,mid,em,red,er'.split(','))
    for i,r in enumerate(R): ww.writerow([r['bjd_tdb']]+['%.3f'%x for x in (al[0][i],al[1][i],bl[0][i],bl[1][i],md[0][i],md[1][i],rd[0][i],rd[1][i])])
    u=np.array([float(r['velocity_km_s'])*1000 for r in R]); print('against the published speeds: scatter of the difference %.2f m/s, r %.3f'%((al[0]-u).std(),np.corrcoef(al[0],u)[0,1]))
