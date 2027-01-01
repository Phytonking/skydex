"""Own speeds from HARPS (h) or ESPRESSO (e) 1D spectra: each 40-Angstrom piece against the mean spectrum (shift + level, slope, curve), then a weighted mean; colours apart; line width and calcium too. python own.py h|e"""
import csv,sys,glob,os,numpy as np
from astropy.io import fits
from multiprocessing import Pool
I=sys.argv[1]; c=299792458.; STEP={'h':800,'e':500}[I]; HI={'h':6865,'e':7780}[I]; LO={'h':4010,'e':3900}[I]
BAD=[(5300,5340),(5870,5920),(6270,6330),(6465,6590),(6860,6960),(7150,7350),(7580,7720)]
if I=='e': BAD=BAD[1:]
CH=[(a,a+40) for a in range(LO,HI-40,40) if not any(a<y and a+40>x for x,y in BAD)]; G=np.arange(np.log(LO-15),np.log(HI),STEP/c); lam=np.exp(G)
files=[f for f in sorted(glob.glob(f'd/{I}/*.fits')) if float((lambda H:H.get('TEXPTIME',H.get('EXPTIME')))(fits.getheader(f)))<1900]  # three long stacks (2023, 2025) have another format
def tri(w,f,c0,fw): k=np.clip(1-abs(w-c0)/fw,0,None); return (f*k).sum()/k.sum()
def load(f):
    h=fits.open(f); H=h[0].header; d=h[1].data; w=np.ravel(d['WAVE_AIR' if 'WAVE_AIR' in d.names else 'WAVE']).astype(float); y=np.ravel(d['FLUX']).astype(float)
    k=np.isfinite(y)&(w>0); w,y=w[k],y[k]
    b=next((float(H[k]) for k in('HIERARCH ESO DRS BJD','HIERARCH ESO QC BJD') if k in H),np.nan); rv=next((float(H[k]) for k in('HIERARCH ESO DRS CCF RVC','HIERARCH ESO QC CCF RV') if k in H),np.nan)
    fw=next((float(H[k]) for k in('HIERARCH ESO DRS CCF FWHM','HIERARCH ESO QC CCF FWHM') if k in H),np.nan)
    z=1+16.8e3/c; W=w/z; bx=lambda c0,b:y[abs(W-c0)<b/2].mean(); S=(tri(W,y,3968.470,1.09)+tri(W,y,3933.664,1.09))/(bx(3901.07,20)+bx(4001.07,20))
    g=np.interp(G,np.log(w),y); return (g/np.median(g)).astype(np.float32),b,rv,fw,S,float(H['MJD-OBS']),float(H.get('TEXPTIME',H.get('EXPTIME')))
def init(): global F,TT,D1,D2; F=np.load(f'd/F{I}.npy',mmap_mode='r'); TT=np.load(f'd/T{I}.npy'); D1=np.gradient(TT,G)/c; D2=np.gradient(D1,G)/c*1e6
def meas(i):
    y=F[i].astype(float); o=[]
    for a,b in CH:
        k=(lam>=a)&(lam<b); x=np.linspace(-1,1,k.sum()); T=TT[k]; X=np.c_[T,T*x,T*x*x,-D1[k],D2[k]]; w=1/np.sqrt(np.maximum(T,.02)); q=np.ones(len(x))
        for _ in range(3): W=w*q; z=np.linalg.lstsq(X*W[:,None],y[k]*W,rcond=None)[0]; r=(y[k]-X@z)*w; s=1.4826*np.median(np.abs(r)); q=(np.abs(r)<4*s).astype(float)
        C=np.linalg.inv((X*W[:,None]).T@(X*W[:,None])); o.append((z[3]/z[0],s*np.sqrt(C[3,3])/z[0],z[4]/z[0],s*np.sqrt(C[4,4])/z[0]))
    return o
if __name__=='__main__':
    with Pool(8) as p: L=p.map(load,files,chunksize=2)
    Z=np.array([l[0] for l in L]); np.save(f'd/F{I}.npy',Z); sh=np.zeros(len(Z)); n=len(G)
    for it in range(2):
        S=np.zeros_like(Z); lev=np.zeros_like(Z[:12]); m12=max(1,len(Z)//12)
        for i in range(len(Z)):
            y=np.interp(G,G-sh[i]/c,Z[i]); q=np.convolve(y[::50],np.ones(41)/41,'same'); q=np.interp(np.arange(n),np.arange(len(q))*50,q); S[i]=y/q
            if i%m12==0 and i//m12<12: lev[i//m12]=q
        np.save(f'd/T{I}.npy',np.median(S,0)*np.median(lev,0)); del S
        with Pool(9,initializer=init) as p: M=np.array(p.map(meas,range(len(Z)),chunksize=2))
        v,e=M[:,:,0],M[:,:,1]; v=v-np.median(v,0); lm=np.array([a+20 for a,_ in CH]); sc=np.array([1.4826*np.median(np.abs(v[:,j]-np.median(v,1))) for j in range(len(CH))]); w=1/(e**2+np.maximum(sc**2-np.median(e,0)**2,0)); w[:,sc>4*np.median(sc)]=0
        mean=lambda k:(np.average(v[:,k],axis=1,weights=w[:,k]),1/np.sqrt(w[:,k].sum(1)))
        al=mean(lm>0); sh=al[0]; print(I,'round',it,'pieces',int((w.sum(0)>0).sum()),'of',len(CH),'median error %.2f, scatter %.2f m/s'%(np.median(al[1]),al[0].std()),flush=True)
    bl=mean(lm<4900); md=mean((lm>=4900)&(lm<5500)); rd=mean(lm>=5500); ww=1/M[:,:,3]**2; wid=np.average(M[:,:,2]-np.median(M[:,:,2],0),axis=1,weights=ww*(w>0))
    o=csv.writer(open(f'own_{I}.csv','w'),lineterminator='\n'); o.writerow('file,bjd,mjd,exp,v,e,blue,eb,mid,em,red,er,width,S,drs_rv,drs_fwhm'.split(','))
    for i,f in enumerate(files): o.writerow([os.path.basename(f)[:-5],'%.5f'%L[i][1],'%.5f'%L[i][5],'%.0f'%L[i][6]]+['%.3f'%x for x in (al[0][i],al[1][i],bl[0][i],bl[1][i],md[0][i],md[1][i],rd[0][i],rd[1][i],wid[i])]+['%.5f'%L[i][4],L[i][2],L[i][3]])
