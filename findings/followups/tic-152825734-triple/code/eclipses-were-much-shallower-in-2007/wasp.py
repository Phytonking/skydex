"""SuperWASP 2006-2008: the star against its neighbours, out-of-eclipse nights levelled; same path for every neighbour. Writes w.npz (time on the BTJD clock, magnitude change, star index)."""
import glob,numpy as np
from astropy.io import fits
T='225830.28-404244.8'
fs=sorted(glob.glob('d/w/*.fits'),key=lambda f:T not in f);L=[]
for f in fs:
    d=fits.getdata(f);y=np.array(d['TAMFLUX2'],float);k=(y>0)&np.isfinite(y);L.append((np.array(d['IMAGEID'])[k].astype(str),np.array(d['TMID'],float)[k],-2.5*np.log10(y[k])))
im=sorted({i for l in L for i in l[0]});ix={v:k for k,v in enumerate(im)};M=np.full((len(L),len(im)),np.nan,np.float32);tm=np.zeros(len(im))
for k,(i,t,m) in enumerate(L):
    j=np.array([ix[v] for v in i]);M[k,j]=m-np.median(m);tm[j]=t
cam=np.array([v[:3] for v in im]);t=2453005.5+tm/86400+65.2/86400-2457000
for c in np.unique(cam):M[:,cam==c]-=np.nanmedian(M[:,cam==c],1)[:,None]
n=1.4826*np.nanmedian(abs(M),1);q=np.where((n<np.nanpercentile(n,70))&(np.arange(len(L))>0))[0]
ok=np.isfinite(M[q]).sum(0)>=25;R=np.full_like(M,np.nan)
for k in range(len(L)):o=q[q!=k];R[k]=M[k]-np.nanmedian(M[o],0)
R[:,~ok]=np.nan;print('stars',len(L),'images',len(im),'cameras',dict(zip(*np.unique(cam,return_counts=True))),'comparison',len(q),'noise of the star %.3f mag, neighbours %.3f'%(1.4826*np.nanmedian(abs(R[0]-np.nanmedian(R[0]))),np.nanmedian(n)));print('dates',t.min().round(1),t.max().round(1),'good readings of the star',np.isfinite(R[0]).sum())
np.savez('d/w.npz',t=t,R=R,cam=cam)
