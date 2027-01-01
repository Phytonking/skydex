"""From each NIRSpec cube: find the disc centre, save the disc spectrum and the mean spectrum of rings off the limb (2.58-2.76 micron)."""
import sys,glob,numpy as np,warnings;from astropy.io import fits
warnings.filterwarnings('ignore')
R={'001':.330,'005':.180,'006':.108}            # disc radii, arcsec
RING=[(.2,.5),(.5,.8),(.8,1.2),(1.2,1.6)]       # distance from the limb, arcsec
def cube(fn,l1=2.575,l2=2.765):
    h=fits.open(fn,memmap=False);H=h['SCI'].header;n=h['SCI'].shape[0];w=H['CRVAL3']+(np.arange(n)+1-H['CRPIX3'])*H['CDELT3'];i=np.where((w>l1)&(w<l2))[0];s=slice(i[0],i[-1]+1)
    return w[s],np.array(h['SCI'].data[s],float),np.array(h['DQ'].data[s]),H
def rings(fn,R0,ring,pix=.1):
    w,c,q,H=cube(fn);c[(q&1)>0]=np.nan;m=np.nanmedian(c,0);y,x=np.indices(m.shape);b=np.where(m>.3*np.nanmax(m),m,0);cy,cx=(b*y).sum()/b.sum(),(b*x).sum()/b.sum();r=np.hypot(y-cy,x-cx)*pix
    disc=np.nanmean(c[:,(r<max(.12,R0-.1))],1);out=[]
    for a,z in ring:
        k=(r>=R0+a)&(r<R0+z)&(np.isfinite(c).mean(0)>.97);v=c[:,k];ref=np.nanmedian(v,0);d=v-ref-(0)      # each pixel relative to its own level
        # robust mean: fill gaps with pixel level x disc shape, clip strong outliers
        g=disc/np.median(disc);z0=v-g[:,None]*ref;s=1.48*np.nanmedian(abs(z0-np.nanmedian(z0,1)[:,None]),1)[:,None];z0[abs(z0-np.nanmedian(z0,1)[:,None])>4*s]=np.nan
        out.append(np.nanmean(z0,1)+g*ref.mean())
    return w,disc,np.array(out),(cy,cx)
if __name__=='__main__':
    for o in sys.argv[1:]:
        for f in sorted(glob.glob(f'd/jw01244{o}001_03101_*_s3d.fits')):
            n=f.split('_')[2][-1]
            try:w,D,S,c=rings(f,R[o],RING)
            except Exception as e:print(f,'skipped',e);continue
            np.savez(f'd/ring_{o}_{n}.npz',w=w,D=D,S=S);print(o,n,'centre',np.round(c,2),'disc %.0f'%np.median(D),'rings',np.round(np.median(S,1),1))
