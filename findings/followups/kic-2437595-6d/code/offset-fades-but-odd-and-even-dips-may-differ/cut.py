"""Download each Kepler strip of NGC 6791 (100000931, 100000941), keep 23 x 23 pixels around KIC 2437595, drop the rest."""
import os,re,sys,requests,numpy as np,io,gzip;from astropy.io import fits;from astropy.wcs import WCS;from multiprocessing import Pool
RA,DE=290.236554,37.768381;B='https://stpubdata.s3.amazonaws.com/kepler/public/target_pixel_files/1000/';W=11
def job(a):
    s,d=a;o=f'd/k/{s}_{d}.npz'
    if os.path.exists(o):return o,'have'
    r=requests.get(f'{B}{s}/kplr{s}-{d}_lpd-targ.fits.gz',timeout=110)
    if r.status_code!=200:return o,r.status_code
    h=fits.open(io.BytesIO(gzip.decompress(r.content)));H=h[1].header;ap=h[2];w=WCS(ap.header);x,y=w.all_world2pix(RA,DE,0);c0,r0=ap.header['CRVAL1P'],ap.header['CRVAL2P'];ny,nx=ap.data.shape;cx,cy=int(round(float(x))),int(round(float(y)))
    a,b,c,e=max(0,cx-W),min(nx,cx+W+1),max(0,cy-W),min(ny,cy+W+1)
    if a>=b or c>=e:return o,'star not here (%.0f %.0f in %d x %d)'%(x,y,nx,ny)
    d1=h[1].data;F=np.array(d1['FLUX'][:,c:e,a:b],np.float32);np.savez(o,t=np.array(d1['TIME'],float),q=np.array(d1['QUALITY'],int),F=F,col=np.arange(a,b)+c0,row=np.arange(c,e)+r0,quarter=h[0].header['QUARTER'],mod=h[0].header['MODULE'],out=h[0].header['OUTPUT'],wcs=ap.header.tostring(),c0=c0,r0=r0,p1=np.array(d1['POS_CORR1'],float),p2=np.array(d1['POS_CORR2'],float))
    return o,'%d x %d at %.1f %.1f'%(b-a,e-c,x,y)
if __name__=='__main__':
    D='2009166043257 2009259160929 2009350155506 2010078095331 2010174085026 2010265121752 2010355172524 2011073133259 2011177032512 2011271113734 2012004120508 2012088054726 2012179063303 2012277125453 2013011073258 2013098041711 2013131215648'.split()
    with Pool(4) as p:
        for r in p.imap_unordered(job,[(s,d) for d in D for s in('100000941','100000931')]):print(*r,flush=True)
