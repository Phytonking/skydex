"""Control of the sign: other bright stars with a Gaia DR4 orbit from positions (same type of solution, velocities marked as used). Does the listed orbit give the right direction of the speeds?"""
import csv,io,sys,requests,numpy as np
from multiprocessing.pool import ThreadPool
from tap import tap
def kv(t,P,Tp,e,w):
    M=2*np.pi*(((t-Tp)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(n+w)+e*np.cos(w)
def one(r):
    f=lambda k:float(r[k]);P,e,w,i,Tp=f('period'),f('eccentricity'),np.radians(f('arg_periastron')),np.radians(f('inclination')),f('t_periastron')+2739.375
    K=2*np.pi*f('semi_major_axis')/f('parallax')*149597870.7*np.sin(i)/(P*86400*np.sqrt(1-e*e))
    try:
        v=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID='Gaia DR4 '+r['source_id'],FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PARAMETERS_RVS_SINGLE'),timeout=60).text
        q=np.array([(float(x['obs_time_rv']),float(x['radial_velocity']),float(x['radial_velocity_error'])) for x in csv.DictReader(io.StringIO(v)) if x['radial_velocity'] and x['radial_velocity_error']])
        t,y,s=q.T;s=np.hypot(s,.5);W=K*kv(t,P,Tp,e,w);A=np.c_[np.ones(len(t)),W]/s[:,None];c=np.linalg.lstsq(A,y/s,rcond=None)[0];C=np.linalg.inv(A.T@A)[1,1]**.5
        return r['source_id'],r['solution_type'],P,K,len(t),c[1],C*max(1,np.sqrt((((y/s-A@c)**2).sum())/max(1,len(t)-2)))
    except Exception as x:return r['source_id'],r['solution_type'],P,K,0,np.nan,np.nan
if __name__=='__main__':
    TY=sys.argv[1];tap("SELECT TOP 40 n.source_id,n.solution_type,n.period,n.eccentricity,n.arg_periastron,n.inclination,n.t_periastron,n.semi_major_axis,n.parallax,n.rv_used,g.phot_g_mean_mag FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS g ON g.source_id=n.source_id WHERE n.solution_type='"+TY+"'"+(" AND n.rv_used='1'" if TY=='Orbital' else '')+" AND g.phot_g_mean_mag<9.5 AND n.period BETWEEN 200 AND 900 AND n.significance>40 AND n.inclination BETWEEN 50 AND 130 AND g.rv_nb_transits>15",f'ctrl_{TY}.csv')
    R=list(csv.DictReader(open(f'ctrl_{TY}.csv')));print('stars',len(R))
    with ThreadPool(8) as p:O=p.map(one,R)
    g=[o for o in O if np.isfinite(o[5]) and o[3]>2 and abs(o[5])>4*o[6]];h=[o for o in g if .9<abs(o[5])<1.1]
    for o in O:print('%s %s P %.0f expected swing %.1f km/s, %d speeds: w = %+.2f +- %.2f'%o)
    print('clear cases',len(g),'| direction as listed (w>0):',sum(o[5]>0 for o in g),'| swapped (w<0):',sum(o[5]<0 for o in g),'| size right within 10 percent: %d, as listed %d, swapped %d'%(len(h),sum(o[5]>0 for o in h),sum(o[5]<0 for o in h)))
