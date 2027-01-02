"""Hot template stars: bright, slowly turning single B stars from Gaia DR4, single spectra averaged at rest."""
import csv,requests,zipfile,io,numpy as np
from multiprocessing.pool import ThreadPool
from tap import tap
def one(r):
    i=r['source_id'];P=dict(ID='Gaia DR4 '+i,FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD');u='https://gea.esac.esa.int/data-server/data'
    try:
        z=requests.get(u,params=dict(P,RETRIEVAL_TYPE='EPOCH_SPECTRUM_RVS'),timeout=90).content;v=requests.get(u,params=dict(P,RETRIEVAL_TYPE='EPOCH_PARAMETERS_RVS_SINGLE'),timeout=90).text
        V={x['transit_id']:float(x['radial_velocity']) for x in csv.DictReader(io.StringIO(v)) if x['radial_velocity']};C=299792.458;G=np.arange(np.log(8450.),np.log(8720.),9/C);S=[];Z=zipfile.ZipFile(io.BytesIO(z));sd=np.std(list(V.values()));m0=np.median(list(V.values()))
        for m in Z.namelist():
            R=[x for x in csv.DictReader(io.StringIO(Z.read(m).decode())) if x['flux']];w=np.array([float(x['wavelength'])*10 for x in R]);y=np.array([float(x['flux']) for x in R]);S.append(np.interp(G,np.log(w)-m0/C,y,left=np.nan,right=np.nan))
        return r,sd,len(S),G,np.nanmedian(np.array(S),0)
    except Exception as x:return r,np.nan,0,None,str(x)[:80]
if __name__=='__main__':
    I='2932263546963330176,6204661767584359296,240396917357085696,2082600680879393408,1632499034644723968,1932278646577186688,63808168751202176'
    tap(f"SELECT source_id,phot_g_mean_mag,teff,logg,vbroad,rv_nb_transits,radial_velocity,radial_velocity_error,parallax FROM gaiadr4.gaia_source WHERE source_id IN ({I}) ORDER BY phot_g_mean_mag",'bt.csv')
    R=list(csv.DictReader(open('bt.csv')));k=0
    with ThreadPool(7) as p:
        for r,sd,n,G,s in p.imap(one,R):
            ok=G is not None and sd<8;print(r['source_id'],'G %.1f teff %.0f logg %.2f width %.0f'%tuple(float(r[q]) for q in('phot_g_mean_mag','teff','logg','vbroad')),'speeds scatter %.1f'%sd,'spectra',n,'used as B%d depth %.3f'%(k,np.nanmin(s)) if ok else 'not used',flush=True)
            if ok:np.save(f'btpl_{k}.npy',np.array([G,s]));k+=1
