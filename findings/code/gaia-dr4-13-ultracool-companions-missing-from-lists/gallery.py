"""picture of every system in the reddest public survey image; circle = where Gaia DR4 puts the companion at the survey date"""
import json,os,urllib.request,urllib.parse,numpy as np,warnings; warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import rotate,shift
F=lambda r,k:float(r[k]); L={x['d']['source_id']:x for x in json.load(open('new4/fl2.json'))}
N=[('5249745436530013824','2M0951-6318 AB','K'),('3402171177165530112','J0528+2058','y'),('492483631882723712','J0313+6704','y'),('3071028889407882368','HD 68972','K'),('5443893385806317440','J1038-3600','K'),('3115658238179076736','LSPM J0700+0205','y'),('581485730896673408','J0847+0417','y'),('210417667671898368','TYC 3365-403-1','y'),('3749191920364231168','J1029-1503','K'),('571831365971285504','LP 4-132','y'),('5640849316010322432','J0847-3207','K'),('3623437275096400640','LP 737-76','K'),('3725933027484694656','J1334+0934','y'),('4704688557356773376','TOI-209','K'),('5383323794198148224','J1118-4131','K')]
N=[z for z in N if z[1] not in('TOI-209','J0528+2058')]
def get(i,b,fov,n=240):
    p=f'new4/img/g_{i}_{b}.fits'
    if not os.path.exists(p):
        h=L[i]['h']; hp={'K':'wfau.roe.ac.uk/P/VISTA/VHS/K','J':'wfau.roe.ac.uk/P/VISTA/VHS/J','y':'CDS/P/PanSTARRS/DR1/y','z':'CDS/P/PanSTARRS/DR1/z'}[b]
        open(p,'wb').write(urllib.request.urlopen('https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=hp,width=n,height=n,fov=fov/3600,projection='TAN',coordsys='icrs',ra=F(h,'ra'),dec=F(h,'dec'),format='fits')),timeout=40).read())
    return fits.open(p)[0]
if __name__=='__main__':
    fig,ax=plt.subplots(3,10,figsize=(22,7.4)); ax=ax.reshape(3,5,2); [a.axis('off') for a in ax.reshape(-1)[26:]]
    for k,(i,nm,b) in enumerate(N):
        x=L[i]; h,d=x['h'],x['d']; fov=max(14,2.6*x['sep']); 
        H=get(i,b,fov); im=np.nan_to_num(H.data.astype(float)); w=WCS(H.header); t={'K':2012.5,'y':2012.5}[b]-2017.5; px=fov/im.shape[0]
        P=[w.all_world2pix([[F(s,'ra')+t*F(s,'pmra')/3.6e6/np.cos(np.radians(F(s,'dec'))),F(s,'dec')+t*F(s,'pmdec')/3.6e6]],0)[0] for s in(h,d)]
        from scipy.ndimage import center_of_mass
        cx,cy=P[0]; r=int(1.2/px); xi,yi=int(round(cx)),int(round(cy)); s=im[yi-r:yi+r+1,xi-r:xi+r+1]; s=s-np.median(im); s[s<s.max()*.4]=0; c=center_of_mass(s) if s.max()>0 else (r,r); dx,dy=c[1]+xi-r-cx,c[0]+yi-r-cy
        cx+=dx; cy+=dy; ctr=(np.array(im.shape)-1)/2; A=shift(im,(ctr[0]-cy,ctr[1]-cx),order=1,mode='nearest'); sub=A-A[::-1,::-1]; q=(P[1][0]-P[0][0]+ctr[1],P[1][1]-P[0][1]+ctr[0])
        for j,(D,u) in enumerate(((A,0),(sub,1))):
            a=ax[k//5,k%5,j]; m=np.median(D); sg=1.48*np.median(abs(D-m))+1e-9
            a.imshow(np.arcsinh((D-m)/sg/3),origin='lower',cmap='gray_r',vmin=-1 if not u else -3,vmax=5 if not u else 3); a.add_patch(plt.Circle(q,1.0/px,fc='none',ec='#d6336c',lw=1.6)); a.set_xticks([]); a.set_yticks([])
            if j==0: a.set_title(f'{nm}',fontsize=10,loc='left'); a.text(.03,.03,f'{x["sep"]:.1f}", {b}',transform=a.transAxes,fontsize=8,color='#1c7ed6')
            else: a.set_title('star removed',fontsize=8,loc='left',color='#555')
        pix=sub[int(q[1])-2:int(q[1])+3,int(q[0])-2:int(q[0])+3]; rr=np.hypot(*np.indices(sub.shape)-np.array(q)[::-1][:,None,None]); R0=np.hypot(*(np.indices(sub.shape)-ctr[:,None,None])); ring=(abs(R0-x['sep']/px)<1.2/px)&(rr>1.5/px); print(nm,b,'S/N in ring',round(float((pix.mean()-np.median(sub[ring]))/(1.48*np.median(abs(sub[ring]-np.median(sub[ring])))+1e-9)),1))
    plt.subplots_adjust(.01,.01,.99,.95,.03,.14); plt.savefig('new4/gal.png',dpi=90)
