"""Loads Gaia's single RVS spectra on one even grid in log wavelength."""
import zipfile,io,sys,numpy as np,pandas as pd
C=299792.458
def times(k):
    o=[]
    for m in('DOUBLE','SINGLE'):r=pd.read_csv(f'd/{k}.EPOCH_PARAMETERS_RVS_{m}');r['t']=r.obs_time_rv+r.obs_time_bary_corr/8.64e13-1802.5;r['kind']=m;r['v']=r.radial_velocity_single if m=='DOUBLE' else r.radial_velocity;o.append(r)
    return pd.concat(o,ignore_index=True)
def spectra(k):
    r=times(k);z=zipfile.ZipFile(f'd/{k}.sp.zip');D={}
    for n in z.namelist():d=pd.read_csv(io.BytesIO(z.read(n)));D[int(d.transit_id[0])]=d
    r=r[[int(i) in D for i in r.transit_id]];n=1024;lg=np.linspace(np.log(847.2),np.log(871.5),n);X=[];W=[]
    for i in r.transit_id:
        d=D[int(i)];w=d.wavelength.to_numpy();f=d.flux.to_numpy();e=d.flux_error.to_numpy();q=np.isfinite(f+e)&(e>0);m=np.median(f[q]);y=np.interp(lg,np.log(w[q]),f[q]/m);x=np.linspace(-1,1,n);y=y/np.polyval(np.polyfit(x,y,3),x)-1;X.append(y*np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/40,0,1));W.append((m/np.median(e[q]))**2)
    return r,np.array(X),np.array(W),(lg[1]-lg[0])*C
