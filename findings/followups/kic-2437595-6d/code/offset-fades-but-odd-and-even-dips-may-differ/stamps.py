"""Cut a picture of every Gaia star (G 16-21) out of the six long exposures, find its place, and save. One row per star and exposure."""
import numpy as np,warnings,csv;from astropy.io import fits;from astropy.wcs import WCS;from multiprocessing import Pool
warnings.filterwarnings('ignore');H=30;E=['ln','lp','m0','m2','m6','m8']
g=[r for r in csv.DictReader(open('d/gaia.csv')) if r['phot_g_mean_mag']];G=np.array([[float(r[k] or 0) for k in('ra','dec','phot_g_mean_mag','pmra','pmdec','phot_bp_mean_mag','phot_rp_mean_mag')] for r in g]);ID=[r['source_id'] for r in g]
dt=2005.53-2017.5;RA=G[:,0]+G[:,3]*dt/3.6e6/np.cos(np.radians(G[:,1]));DE=G[:,1]+G[:,4]*dt/3.6e6
def job(e):
    h=fits.open(f'd/s3/{e}.fits');o={}
    for x in(1,4):
        s=h[x].data.astype(float);q=h[x+2].data;w=WCS(h[x].header,h);px,py=w.all_world2pix(RA,DE,0,quiet=True);ok=(px>H+6)&(px<s.shape[1]-H-7)&(py>H+6)&(py<s.shape[0]-H-7)
        # overall shift from bright unsaturated-ish stars: offset of light centroid
        d=[]
        for i in np.where(ok&(G[:,2]>18.5)&(G[:,2]<20))[0]:
            a,b=int(round(px[i])),int(round(py[i]));c=s[b-9:b+10,a-9:a+10];k=np.unravel_index(c.argmax(),c.shape);d.append((k[1]-9+a-px[i],k[0]-9+b-py[i]))
        sh=np.median(d,0)
        for i in np.where(ok&(G[:,2]>16)&(G[:,2]<20.98))[0]:
            cx,cy=px[i]+sh[0],py[i]+sh[1]
            for _ in range(6):
                a,b=int(round(cx)),int(round(cy));yy,xx=np.mgrid[b-3:b+4,a-3:a+4];c=s[b-3:b+4,a-3:a+4];c=np.clip(c-np.median(s[b-15:b+16,a-15:a+16]),0,70000);cx,cy=(c*xx).sum()/c.sum(),(c*yy).sum()/c.sum()
            a,b=int(round(cx)),int(round(cy))
            if abs(cx-px[i]-sh[0])>2 or abs(cy-py[i]-sh[1])>2 or not(H<a<s.shape[1]-H-1 and H<b<s.shape[0]-H-1):continue
            o[i]=(x,cx,cy,s[b-H:b+H+1,a-H:a+H+1].astype(np.float32),q[b-H:b+H+1,a-H:a+H+1])
        print(e,x,'shift',np.round(sh,2),h[0].header['EXPTIME'],h[x].header.get('BUNIT'),flush=True)
    return o
if __name__=='__main__':
    with Pool(6) as p:R=p.map(job,E)
    k=[i for i in R[0] if all(i in r and r[i][0]==R[0][i][0] for r in R)];print(len(k),'stars in all six')
    np.savez('d/stamps.npz',idx=np.array(k),G=G[k],ID=np.array(ID)[k],chip=np.array([R[0][i][0] for i in k]),xy=np.array([[r[i][1:3] for r in R] for i in k]),S=np.array([[r[i][3] for r in R] for i in k]),Q=np.array([[r[i][4] for r in R] for i in k]))
