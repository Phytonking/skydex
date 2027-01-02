"""Template stars: quiet, slowly turning single stars with many Gaia DR4 spectra, by temperature. Their single spectra are averaged in the rest frame."""
import csv,os,subprocess,sys,requests,zipfile,io,numpy as np
from multiprocessing.pool import ThreadPool
from tap import tap
def q(a):
    n,t,g=a;f=f'd/t_{n}.csv'
    tap(f"SELECT TOP 4 source_id,phot_g_mean_mag,teff,logg,mh,vbroad,rv_nb_transits,radial_velocity,radial_velocity_error FROM gaiadr4.gaia_source WHERE phot_g_mean_mag BETWEEN 6 AND {9.5 if n[0] in 'KM' else 8} AND teff BETWEEN {t-90 if n in('M0','K7','K5') else t-60} AND {t+90 if n in('M0','K7','K5') else t+60} AND logg BETWEEN {g-.12} AND {g+.12} AND {'mh BETWEEN -0.35 AND 0.15 AND vbroad<14 AND rv_nb_transits>20 AND radial_velocity_error<0.25' if n in('F2','F3','F4','F6') else ('mh BETWEEN -0.5 AND 0.3 AND vbroad<12 AND rv_nb_transits>20 AND radial_velocity_error<0.25' if n in('M0','K7','K5') else 'mh BETWEEN -0.3 AND 0.1 AND vbroad<9 AND rv_nb_transits>20 AND radial_velocity_error<0.15')} ORDER BY phot_g_mean_mag",f)
    r=next(csv.DictReader(open(f)));i=r['source_id'];P=dict(ID='Gaia DR4 '+i,FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD');z=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(P,RETRIEVAL_TYPE='EPOCH_SPECTRUM_RVS'),timeout=100).content;v=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(P,RETRIEVAL_TYPE='EPOCH_PARAMETERS_RVS_SINGLE'),timeout=100).text
    V={x['transit_id']:x for x in csv.DictReader(io.StringIO(v))};C=299792.458;G=np.arange(np.log(8470.),np.log(8700.),3/C);S=[]
    Z=zipfile.ZipFile(io.BytesIO(z))
    for m in Z.namelist():
        R=[x for x in csv.DictReader(io.StringIO(Z.read(m).decode())) if x['flux']];k=R[0]['transit_id']
        if k not in V or not V[k]['radial_velocity']:continue
        w=np.array([float(x['wavelength'])*10 for x in R]);y=np.array([float(x['flux']) for x in R]);S.append(np.interp(G,np.log(w)-float(V[k]['radial_velocity'])/C,y,left=np.nan,right=np.nan))
    s=np.nanmedian(np.array(S),0);np.save(f'tpl_{n}.npy',np.array([np.exp(G),s]));return n,dict(r),len(S),round(float(np.nanmin(s)),3)
if __name__=='__main__':
    with ThreadPool(6) as p:
        for o in p.imap(q,[('M2',3600,4.75),('M0',3850,4.68),('K5',4400,4.62),('K3',4800,4.6),('G8',5400,4.5)]):print(*o,flush=True)
