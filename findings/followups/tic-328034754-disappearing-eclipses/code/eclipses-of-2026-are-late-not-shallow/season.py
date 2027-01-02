"""Every season of every resolved or blended survey: tilt (so depth) and a time shift for each of the two eclipses, fitted together. ATLAS and ZTF see the star alone; ASAS-SN sees it with its neighbour, its dilution is one number for all years."""
import csv,sys,numpy as np,pandas as pd
from geo import *
SH=np.round(np.arange(-.30,.3001,.01),3)
def bins(t,y,g,w=.03):
    """means of readings of one filter/camera within 0.03 d"""
    o=[]
    for c in np.unique(g):
        k=np.where(g==c)[0];k=k[np.argsort(t[k])];b=np.floor(t[k]/w)
        for v in np.unique(b):j=k[b==v];o.append((t[j].mean(),np.median(y[j]),len(j)))
    return np.array(sorted(o))
def atlas():
    a=pd.concat([pd.read_csv(f'entry/atlas_clean_primary_part{i}.csv') for i in(1,2)]);f=np.where(a.F=='o',10**(-.4*(13.05-23.9)),10**(-.4*(13.24-23.9)));return a.bjd.to_numpy()-2457000,1+a.du.to_numpy()/f,a.F.to_numpy().astype(str)
def ztf():
    o=[]
    for b in 'gr':
        z=pd.read_csv(f'd/ztf_{b}.csv');z=z[(z.catflags==0)&(z.magerr<.05)]
        for i,q in z.groupby('oid'):o.append((q.hjd.to_numpy()-2457000+.0008,10**(-.4*(q.mag.to_numpy()-np.median(q.mag))),np.full(len(q),f'{b}{i}')))
    return [np.concatenate(v) for v in zip(*o)]
def asas():
    s=pd.read_csv('d/asas.csv',comment='#');s=s[(s.flux_err<5)&(s.detected==1)&s.quality.isin([0,1,2,4,2048])];t=s.bjd.to_numpy()-2457000;c=(s.camera+s.band).to_numpy().astype(str);y=np.full(len(t),np.nan)
    for k in np.unique(c):
        for yr in np.unique(np.floor((t+200)/365)):
            j=(c==k)&(np.floor((t+200)/365)==yr)
            if j.sum()>8:y[j]=s.flux.to_numpy()[j]/np.median(s.flux.to_numpy()[j])
    k=np.isfinite(y)&(abs(y-1)<.25);return t[k],y[k],c[k]
def chi(B,dil,sc):
    """misfit for each tilt and shift, A and B apart; B = bins"""
    a,b=dt(B[:,0]);o=[]
    for d in(a,b):
        k=abs(d)<.55;X=np.zeros((len(I),len(SH)))
        for j,s in enumerate(SH):
            for i in range(len(I)):X[i,j]=(np.minimum(((B[k,1]-1+dil*L(i,d[k]-s))/sc)**2,25)).sum()
        o.append(X)
    return o
def scat(B):
    a,b=dt(B[:,0]);k=(abs(a)>.55)&(abs(b)>.55);return 1.48*np.median(abs(B[k,1]-np.median(B[k,1])))
def rng(c):k=np.where(c-c.min()<1)[0];return I[k.min()],I[k.max()]
if __name__=='__main__':
    D=dict(ATLAS=atlas(),ZTF=ztf(),ASASSN=asas());yr=lambda t:2014.94+t/365.25
    for nm,(t,y,g) in D.items():
        B=bins(t,y,g);S=np.floor(yr(B[:,0])+(0. if nm!='ZTF' else 0));print(nm,'bins',len(B),'to BTJD %.1f'%t.max())
        dil=1.
        if nm=='ASASSN':
            best=[]
            for dd in np.arange(.1,.36,.02):
                tot=0
                for s in(2024,2025):
                    k=S==s;cA,cB=chi(B[k],dd,scat(B[k]));z=cA.min(1)+cB.min(1);i0={2024:87.4,2025:87.85}[s];tot+=z[np.argmin(abs(I-i0))]
                best.append((tot,dd))
            dil=min(best)[1];print('  dilution fixed from 2024 and 2025 with the tilt of TESS and ZTF: %.2f'%dil,[(round(a,1),round(b,2)) for a,b in best])
        for s in np.unique(S):
            k=S==s
            if k.sum()<8:continue
            sc=scat(B[k]);cA,cB=chi(B[k],dil,sc);a,b=dt(B[k,0]);flat=cA[0,0]*0;n=[((abs(d)<.25).sum()) for d in(a,b)]
            z0=sum((np.minimum(((B[k,1][abs(d)<.55]-1)/sc)**2,25)).sum() for d in(a,b));z=cA.min(1)+cB.min(1);i=z.argmin();sA,sB=SH[cA[i].argmin()],SH[cB[i].argmin()];zf=(cA[:,30]+cB[:,30]);j=zf.argmin();lo,hi=rng(z)
            print('  %d noise %.3f bins within 6 h A %d B %d | no eclipse %.1f | tilt %.2f (%.2f-%.2f) depth %.3f shifts A %+.2f B %+.2f d misfit %.1f | with no shift: tilt %.2f depth %.3f misfit %.1f'%(s,sc,*n,z0,I[i],lo,hi,MID[i],sA,sB,z.min(),I[j],MID[j],zf.min()))
