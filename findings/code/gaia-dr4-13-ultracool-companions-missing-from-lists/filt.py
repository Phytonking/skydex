"""novelty chain for all matches; prints survivors only"""
import json,csv,sys,subprocess,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as TP
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
R=json.load(open('new4/mw.json')); by={}
for x in sorted(R,key=lambda x:x['sep']): by.setdefault(x['d']['source_id'],x)
R=list(by.values()); print('pairs',len(R)); drop={}
E=np.load('refs/eb/ids.npz'); 
U=list(csv.DictReader(open('refs/ucdc/main.csv'))); ER=[r for f in('finds','taken','dead') for r in csv.DictReader(open(f'refs/eroske/{f}.csv')) if r.get('ra_deg')]; UM=[r for r in csv.DictReader(open('bd/ucs/main.csv'))]
P=lambda rows,a,b:np.array([[F(r,a),F(r,b)] for r in rows]); T=dict(UCDC=P(U,'ra','dec'),ER=P(ER,'ra_deg','dec_deg'),UCSany=P(UM,'ra_j2000_formula','dec_j2000_formula'))
def hit(A,a,d,r): return np.nanmin(np.hypot((A[:,0]-a)*np.cos(np.radians(d)),A[:,1]-d))*3600<r
sky=subprocess.run(['git','-C','../skydex','grep','-ohE','[0-9]{16,19}','upstream/main','--','findings'],capture_output=True,text=True).stdout.split(); sky=set(sky); print('skydex ids',len(sky))
left=[]
for x in R:
    d=x['d']; a,de=F(d,'ra'),F(d,'dec'); c=np.cos(np.radians(de)); w=''
    for A,D in((E['ra1'],E['de1']),(E['ra2'],E['de2'])):
        if ((abs(D-de)*3600<.9)&(abs(A-a)*c*3600<.9)).any(): w='EB'   # the dwarf itself is in a listed pair
    for k,t in T.items():
        if not w and hit(t,a,de,12): w=k
    if not w and d['source_id'] in sky: w='Skydex'
    if w: drop[w]=drop.get(w,0)+1
    else: left.append(x)
print('dropped',drop,'left',len(left)); json.dump(left,open('new4/fl.json','w'))
try:
    print({k:v for k,v in aq('select top 1 * from gaiadr4.nss_resolved_pair')[0].items()})
    print({k:v for k,v in aq('select top 1 * from gaiadr4.optical_pair')[0].items()}); print({k:v for k,v in aq('select top 1 * from gaiadr4.gbms_multiples')[0].items()})
except Exception as e: print(repr(e)[:300])
