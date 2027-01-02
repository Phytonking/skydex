"""Control: do Gaia's speeds of other close pairs drift by themselves? Ordinary pairs with a two-star orbit in DR4, similar brightness; same fit, labels free."""
import csv,os,subprocess,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor
import rv,drift
from scipy.optimize import least_squares
os.makedirs('d/sb',exist_ok=True)
Q="SELECT TOP 40 n.source_id,n.period,n.eccentricity,n.t_periastron,n.arg_periastron,n.semi_amplitude_primary,n.semi_amplitude_secondary,n.center_of_mass_velocity,g.phot_g_mean_mag FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS g ON g.source_id=n.source_id WHERE n.solution_type='SB2' AND n.period BETWEEN 6 AND 40 AND g.phot_g_mean_mag BETWEEN 9.2 AND 10.2 AND g.bp_rp BETWEEN 0.4 AND 0.9 AND n.semi_amplitude_primary BETWEEN 40 AND 110 AND g.dec>20"
if not os.path.exists('sb2.csv'):subprocess.run(['../venv/bin/python','tap.py','sb2.csv',Q])
L=list(csv.DictReader(open('sb2.csv')))
def get(r):
    f='d/sb/%s.csv'%r['source_id']
    if not os.path.exists(f):
        v=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID='Gaia DR4 '+r['source_id'],FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PARAMETERS_RVS_DOUBLE'),timeout=60).text;open(f,'w').write(v)
def one(r):
    if r['source_id']=='2066657521752860544':return
    try:
        D=[]
        for q in csv.DictReader(open('d/sb/%s.csv'%r['source_id'])):
            try:D.append([float(q['obs_time_rv'])-1802.5]+[float(q[k]) for k in('radial_velocity_primary','radial_velocity_primary_error','radial_velocity_secondary','radial_velocity_secondary_error')])
            except ValueError:pass
        D=np.array(sorted(D))
        if len(D)<14:return
        e=float(r['eccentricity'] or 0);w=np.radians(float(r['arg_periastron'] or 0));b=None
        for s in(0,np.pi):
            x0=np.r_[float(r['period']),936.875+float(r['t_periastron']),e*np.cos(w+s),e*np.sin(w+s)+1e-4,float(r['semi_amplitude_primary']),float(r['semi_amplitude_secondary']),float(r['center_of_mass_velocity'])]
            a=drift.fit(D,0,1.5,x0);c=drift.fit(D,1,1.5,np.r_[a[0],0.])
            if b is None or c[1]<b[1][1]:b=(a,c)
        a,c=b;er=np.linalg.pinv(c[2].jac.T@c[2].jac).diagonal()**.5;return('%s P %.3f e %.2f visits %d rms %.1f km/s: drift %+.2f +- %.2f km/s per 1000 d, gain %.1f'%(r['source_id'],c[0][0],np.hypot(c[0][2],c[0][3]),len(D),(c[2].fun*np.hypot(np.r_[c[3][:,2],c[3][:,4]],1.5)).std(),c[0][7],er[7],a[1]-c[1]))
    except Exception as ex:return r['source_id']+' failed '+str(ex)[:60]
if __name__=='__main__':
    from multiprocessing import Pool
    with ThreadPoolExecutor(6) as p:list(p.map(get,L))
    with Pool(9) as p:
        for o in p.imap(one,L,1):
            if o:print(o,flush=True)
