"""DESI DR1 spectra of ultracool dwarfs with known optical types (UltracoolSheet), as templates."""
import csv,json,math,re,sys,time; sys.path[:0]=['run']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
from astropy.coordinates import SkyCoord
R=list(csv.DictReader(open('bd/ucs/main.csv'))); K=list(R[0]); 
def f(r,*k):
    for x in k:
        try: return float(r[x])
        except Exception: pass
    return float('nan')
def num(t):
    m=re.match(r'^(M|L)(\d\.?\d?)',t.strip()); return None if not m else (0 if m[1]=='M' else 10)+float(m[2])
O=[]
for r in R:
    t=num(r.get('spt_opt','') or ''); a,d=f(r,'ra_j2000_formula','ra_j2000'),f(r,'dec_j2000_formula','dec_j2000')
    if t is None or not 6<=t<=15 or not -15<d<80: continue
    if abs(SkyCoord(a,d,unit='deg').galactic.b.deg)<18: continue
    p,q=f(r,'pmra_formula'),f(r,'pmdec_formula')
    if p!=p: continue
    O.append((r['name'],t,r['spt_opt'],a+16*p/3.6e6/math.cos(math.radians(d)),d+16*q/3.6e6))
print(len(O),flush=True)
def g(o):
    for k in range(3):
        try: return [x for v in viz('V/161/zcatdr1',f"&-c={o[3]:.6f}{o[4]:+.6f}".replace('+','%2B')+"&-c.rs=2",9).values() for x in v]
        except Exception: pass
    return []
H=[]
with T(8) as ex:
    for k,(o,h) in enumerate(zip(O,ex.map(g,O))):
        if h: H.append((o,sorted({int(x['TargetID']) for x in h})))
        if k%200==0: print(k,len(H),flush=True)
json.dump(H,open('dsp/ucd.json','w')); print('done',len(H))
