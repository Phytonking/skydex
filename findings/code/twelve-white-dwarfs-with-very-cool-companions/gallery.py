"""Each pair in a blue (left) and a red or infrared (right) survey image. Blue circle: white dwarf. Red circle: cool companion, both at the survey date."""
import json,csv,numpy as np,warnings; warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS
F=lambda r,k:float(r[k]); X={x['w']['source_id']:x for x in json.load(open('wd5/c17.json'))}; T=list(csv.DictReader(open('wd5/companions.csv')))
B={'6531752007098105088':('lg','lz'),'6102183160704340608':('J','K'),'6099223374187787904':('J','K')}
N={'lg':'g','lz':'z','g':'g','y':'y','J':'J','K':'K'}
fig=plt.figure(figsize=(16,7)); gs=fig.add_gridspec(3,4,wspace=.06,hspace=.16,left=.01,right=.99,top=.955,bottom=.01)
for k,r in enumerate(T):
    i=r['wd_gaia_dr4']; x=X[i]; sub=gs[k].subgridspec(1,2,wspace=.03); sw=i in('2966488079752161280','2706480895774745344','2967036285081981312','4527943918622124544','6305318449331112320')
    for j,b in enumerate(B.get(i,('lg','lz') if sw else ('g','y'))):
        H=fits.open(f'wd5/img/{i}_{b}.fits')[0]; im=np.nan_to_num(H.data.astype(float)); W=WCS(H.header); t=(2018 if b[0]=='l' else 2012.5)-2017.5; m=np.median(im); s=1.48*np.median(abs(im-m))+1e-9; a=fig.add_subplot(sub[j]); px=abs(W.wcs.cdelt[0])*3600
        a.imshow(np.arcsinh((im-m)/s/2.5),origin='lower',cmap='gray_r',vmin=-1,vmax=4.2)
        for z,c in((x['w'],'#1c7ed6'),(x['o'],'#d6336c')):
            q=W.all_world2pix([[F(z,'ra')+t*F(z,'pmra')/3.6e6/np.cos(np.radians(F(z,'dec'))),F(z,'dec')+t*F(z,'pmdec')/3.6e6]],0)[0]; a.add_patch(plt.Circle(q,max(.75/px,9),fc='none',ec=c,lw=1.6))
        a.set_xticks([]); a.set_yticks([]); a.text(.04,.04,N[b]+' band',transform=a.transAxes,fontsize=9,bbox=dict(fc='white',ec='none',pad=1.5,alpha=.8))
        if j==0: a.set_title(f"{r['white_dwarf'][:16] if r['white_dwarf'][0]=='W' else r['white_dwarf']}   {x['sep']:.1f}\"",fontsize=11,loc='left')
plt.savefig('wd5/gallery.png',dpi=95)
