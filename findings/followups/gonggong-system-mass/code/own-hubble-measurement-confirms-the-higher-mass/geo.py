"""Where Gonggong was, from JPL Horizons, seen from the Earth's centre: writes geo.csv"""
import urllib.request,urllib.parse,pickle,csv,numpy as np
from two import D,g
T={v:np.mean([f['mjd'] for f in g if f['visit']==v]) for v in D}
rows=[(D[v],t) for v,t in T.items()]
# 2009 and 2010: the entry gives the time the light left and the distance; put the light travel time back
for r in csv.DictReader(open('entry/positions.csv')):
    if r['date']<'2011': rows.append((r['date'],float(r['mjd_light_left'])+float(r['distance_au'])*499.004784/86400))
rows.sort(key=lambda r:r[1])   # Horizons answers in time order
q=dict(format='text',COMMAND="'DES=2007 OR10;'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",TLIST="'"+' '.join('%.6f'%t for _,t in rows)+"'",TLIST_TYPE="'MJD'",TIME_TYPE="'UT'",QUANTITIES="'1,20,21'",CSV_FORMAT="'YES'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'")
t=urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q),timeout=60).read().decode()
if '$$SOE' not in t: print(t[:1500])
L=[l.split(',') for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().split('\n')]
L=sorted(L,key=lambda l:1);S=sorted(range(len(rows)),key=lambda i:rows[i][1])
if len(L)!=len(rows): print('count',len(L))
def jd(s): return s
with open('geo.csv','w') as o:
    o.write('date,mjd_mid,mjd_light_left,distance_au,ra_deg,dec_deg\n')
    for (d,m),l in zip(rows,L): x=[y.strip() for y in l]; print(d,round(m,5),x); n=[float(y) for y in x if y and y.replace('.','').replace('-','').replace('E','').isdigit()]; o.write(f"{d},{m:.5f},{m-n[4]/1440:.5f},{n[2]:.5f},{n[0]:.6f},{n[1]:.6f}\n")
print(open('geo.csv').read())
