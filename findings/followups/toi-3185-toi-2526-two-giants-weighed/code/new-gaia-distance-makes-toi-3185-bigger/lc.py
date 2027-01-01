"""TOI-3185 and TOI-2526: own TESS light from 11x11-pixel cutouts; two apertures; the star's own sun correction; each dip with a local trend"""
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
    D={}
    for f in sorted([x for x in glob.glob(f'd/tc_{ST_}_*/*.fits') if 'tc_2526_12/' not in x],key=lambda x:int(re.search(r'tc_\d+_(\d+)',x)[1])):
        s,t,o,bg,F,r,dt=load(f); ph=(t-T0+P/2)%P-P/2; n=np.round((t-T0)/P).astype(int); print('sector',s,'points',len(t),'step %.0f s'%(dt*86400),'flux %.0f'%np.median(o['small']),'dips covered',[int(i) for i in np.unique(n) if (np.abs(ph[n==i])<.05).sum()>.5*.1/dt])
        for a in AP: D[f'{s}_{a}']=o[a]/np.median(o[a])
        D[f'{s}_t']=t; D[f'{s}_bg']=bg
    np.savez(f'd/lc{ST_}.npz',**D)
