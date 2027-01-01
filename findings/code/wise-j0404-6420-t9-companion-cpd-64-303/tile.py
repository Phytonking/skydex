import urllib.request,urllib.parse,re,json,numpy as np, pyarrow.fs as fs
from astropy.io import fits; from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor as TP
s=fs.S3FileSystem(anonymous=True,region='us-east-1'); R='nasa-irsa-euclid-dr1/dr1/MER/'; ra,de=61.1808,-64.3419
def files(t,k):
    return [x.path for x in s.get_file_info(fs.FileSelector(R+t+'/'+k)) if 'BGSUB-MOSAIC' in x.path]
def hd(t):
    try:
        f=[x for x in files(t,'NISP') if 'NIR-J' in x][0]; b=s.open_input_file(f).read(2880*12); 
        h=fits.Header.fromstring(b[:b.rfind(b'END')+3].decode('ascii','ignore').split('END'+' '*77)[0]); return t,h['CRVAL1'],h['CRVAL2'],f
    except Exception as e: return t,None,str(e)[:60],''
L=sorted(x.path.split('/')[-1] for x in s.get_file_info(fs.FileSelector(R[:-1]))); L=[t for t in L if '102004576'<=t<='102012000']
with TP(16) as ex: O=[o for o in ex.map(hd,L)]
ok=[o for o in O if o[1] is not None]; print(len(L),len(ok),O[0]); ok.sort(key=lambda o:np.hypot((o[1]-ra)*.433,o[2]-de)); print(ok[:4])
from astropy.nddata import Cutout2D; import astropy.units as u; from astropy.coordinates import SkyCoord
for o in ok[:3]:
    for f in files(o[0],'NISP')+files(o[0],'VIS'):
        b=re.search(r'MOSAIC-(NIR-\w|VIS)',f)[1]
        with fits.open('s3://'+f,fsspec_kwargs=dict(anon=True),use_fsspec=True) as h:
            H=h[0] if h[0].header['NAXIS']==2 else h[1]; w=WCS(H.header); p=w.all_world2pix(ra,de,0); print(o[0],b,H.shape,p)
            if 50<p[0]<H.shape[1]-50 and 50<p[1]<H.shape[0]-50:
                x0,x1=max(0,int(p[0])-1000),min(H.shape[1],int(p[0])+1000); y0,y1=max(0,int(p[1])-1000),min(H.shape[0],int(p[1])+1000); d=H.section[y0:y1,x0:x1]; fits.writeto(f't9/euc_{b}_{o[0]}.fits',np.asarray(d),w[y0:y1,x0:x1].to_header(),overwrite=True)
