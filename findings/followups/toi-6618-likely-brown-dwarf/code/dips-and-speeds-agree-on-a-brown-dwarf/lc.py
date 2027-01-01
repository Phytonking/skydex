"""TOI-6618: own TESS light from 11x11-pixel cutouts; two apertures; the star's own sun correction; each dip with a local trend"""
import glob,re,numpy as np
from astropy.io import fits
from clock import corr
from cfg import C as Q,S as ST_
RA,DE,P,T0=Q['ra'],Q['de'],Q['P'],Q['T0']
AP={'small':1.6,'large':2.6,'huge':3.4}
def load(f):
    h=fits.open(f); d=h[1].data; s=int(re.search(r'tc_\d+_(\d+)',f)[1]); t=np.array(d['TIME'],float); c=np.array(d['TIMECORR'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); k=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2)); t,c,F=t[k],c[k],F[k]; t=t-c+corr(t-c+2457000,RA,DE)
    m=np.median(F,0); yy,xx=np.mgrid[:11,:11]; from astropy.wcs import WCS
    x0,y0=WCS(h[2].header).all_world2pix(RA,DE,0); r=np.hypot(xx-x0,yy-y0); faint=(r>3)&(m<np.percentile(m[r>3],35)); bg=np.median(F[:,faint],1); out={}
    for n,a in AP.items():
        w=r<=a; out[n]=(F[:,w]-bg[:,None]).sum(1)
    fr=np.array(h[1].header.get('EXPOSURE',0)); return s,t,out,bg,(F-bg[:,None,None]),r,np.median(np.diff(t))
if __name__=='__main__':
    from multiprocessing import Pool
    fs=sorted(glob.glob(f'd/tc_{ST_}_*/*.fits'),key=lambda x:int(re.search(r'tc_\d+_(\d+)',x)[1])); D={}
    with Pool(6) as p: O=p.map(load,fs,chunksize=1)
    for s,t,o,bg,F,r,dt in O:
        fl=np.median(o['small']); n=np.round((t-T0)/P).astype(int); ph=t-T0-n*P; c=[int(i) for i in np.unique(n) if (np.abs(ph[n==i])<.6).sum()>.25*1.2/dt]
        if c or fl<500: print('sector',s,'points',len(t),'step %.0f s'%(dt*86400),'flux %.0f'%fl,'dip',c)
        for a in AP: D[f'{s}_{a}']=o[a]/np.median(o[a])
        D[f'{s}_t']=t; D[f'{s}_bg']=bg
    np.savez(f'd/lc{ST_}.npz',**D)
    for i in range(-80,30):
        for s in [int(k[:-2]) for k in D if k.endswith('_t')]:
            t=D[f'{s}_t']; x=t-T0-i*P; k=np.abs(x)<.62; inn=k&(np.abs(x)<.14); ou=k&(np.abs(x)>.215)
            if inn.sum()<4 or min((ou&(x<0)).sum(),(ou&(x>0)).sum())<5: continue
            l=[]
            for a in AP: y=D[f'{s}_{a}']; c=np.polyfit(x[ou],y[ou],2); r=y/np.polyval(c,x)-1; r=r/1; l.append('%.0f'%(-np.median(r[inn])*1e6))
            y=D[f'{s}_small']; r=y/np.polyval(np.polyfit(x[ou],y[ou],2),x)-1; b=D[f'{s}_bg']; print('s%d cycle %d depth in three apertures %s ppm, scatter %.0f, sky change %.1f%% of the star'%(s,i,' '.join(l),1.4826*np.median(np.abs(r[ou]))*1e6,100*np.ptp(b[k])*8/1800))
