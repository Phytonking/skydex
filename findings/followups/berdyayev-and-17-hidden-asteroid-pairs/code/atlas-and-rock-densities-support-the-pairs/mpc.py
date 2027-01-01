"""Brightness readings of asteroids sent to the Minor Planet Center, with distances and phase angle from JPL Horizons. mpc.py num num ..."""
import sys,os,json,csv,requests,numpy as np,re,time
from multiprocessing.pool import ThreadPool
from datetime import datetime
def one(n):
    o=f'd/obs_{n}.csv'
    if os.path.exists(o):return n,'have'
    for k in range(4):
        try:
            j=requests.get('https://data.minorplanetcenter.net/api/get-obs',json=dict(desigs=[str(n)],output_format=['ADES_DF']),timeout=100).json();x=j[0]['ADES_DF'];break
        except Exception as e:time.sleep(5)
    else:return n,'failed mpc'
    R=[]
    for r in x:
        if not r.get('mag') or not r['obstime'] or r['obstime']<'2015':continue
        t=datetime.fromisoformat(r['obstime'].replace('Z','+00:00')).timestamp()/86400+2440587.5;R.append((t,r['stn'],r['band'],float(r['mag']),r.get('rmsmag') or ''))
    R.sort();lo,hi=R[0][0]-2,R[-1][0]+3
    q=dict(format='text',COMMAND=f"'{n};'",OBJ_DATA='NO',MAKE_EPHEM='YES',EPHEM_TYPE='OBSERVER',CENTER="'500@399'",START_TIME=f"'JD{lo:.2f}'",STOP_TIME=f"'JD{hi:.2f}'",STEP_SIZE="'2 d'",QUANTITIES="'19,20,24,31'",CSV_FORMAT='YES',CAL_FORMAT='JD')
    for k in range(5):
        try:
            s=requests.get('https://ssd.jpl.nasa.gov/api/horizons.api',params=q,timeout=60).text;b=s[s.index('$$SOE')+5:s.index('$$EOE')].strip().splitlines();break
        except Exception as e:time.sleep(4)
    else:return n,'failed jpl '+s[:200]
    E=np.array([[float(v) for v in (lambda w:(w[0],w[3],w[5],w[7],w[8],w[9]))([c.strip() for c in l.split(',')])] for l in b]);tt=np.array([r[0] for r in R])
    lon=np.degrees(np.unwrap(np.radians(E[:,4])));g=[np.interp(tt,E[:,0],c) for c in(E[:,1],E[:,2],E[:,3],lon,E[:,5])]
    with open(o,'w') as f:
        w=csv.writer(f);w.writerow('jd,stn,band,mag,err,r,delta,alpha,lon,lat'.split(','))
        for r,*v in zip(R,*g):w.writerow([f'{r[0]:.6f}',*r[1:],*[f'{z:.5f}' for z in v]])
    return n,len(R)
if __name__=='__main__':
    os.makedirs('d',exist_ok=True)
    with ThreadPool(4) as p:
        for a in p.imap_unordered(one,sys.argv[1:]):print(*a,flush=True)
