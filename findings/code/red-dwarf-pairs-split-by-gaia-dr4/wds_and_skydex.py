import json,sys,math,re,collections,numpy as np; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as X
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('rdp/c.json')); ids=sorted({p[k]['source_id'] for p in P for k in 'af'}); ch=[ids[i:i+250] for i in range(0,len(ids),250)]
q="select source_id,phot_g_mean_flux,phot_bp_mean_flux,phot_rp_mean_flux,phot_bp_mean_mag,phot_rp_mean_mag,ipd_gof_harmonic_amplitude,ipd_frac_multi_peak,l,b from gaiadr4.gaia_source where source_id in ({})"
with X(5) as x: D={r['source_id']:dict(r) for l in x.map(lambda c:aq(q.format(','.join(c))),ch) for r in l}
# WDS, whole file, by precise position moved with the star's own motion
W=[]
for l in open('refs/wds/w.txt',errors='replace'):
    m=re.search(r'(\d\d)(\d\d)(\d\d\.\d*)([+-])(\d\d)(\d\d)(\d\d\.?\d*)\s*$',l[112:])
    if m: h=m.groups(); W.append(((int(h[0])+int(h[1])/60+float(h[2])/3600)*15,(1 if h[3]=='+' else -1)*(int(h[4])+int(h[5])/60+float(h[6])/3600),l[:60].strip()))
print('WDS',len(W)); wr=np.array([w[0] for w in W]); wd=np.array([w[1] for w in W]); o=np.argsort(wd); wr,wd=wr[o],wd[o]; W=[W[i] for i in o]
SK=set()
import subprocess; open('/tmp/claude-1000/rid.txt','w').write('\n'.join(ids)); SK=collections.defaultdict(set)
for l in subprocess.run(['git','-C','../skydex','grep','-o','-F','-f','/tmp/claude-1000/rid.txt','upstream/main','--','findings'],capture_output=True,text=True).stdout.split('\n'):
    if l.count(':')>=2: _,f,i=l.split(':')[:3]; SK[i].add(f)
for p in P:
    a=p['a']; p['ph']=[D.get(p[k]['source_id']) for k in 'af']; dt=17.5; d=F(a,'dec')-dt*F(a,'pmdec')/3.6e6; r=F(a,'ra')-dt*F(a,'pmra')/3.6e6/math.cos(math.radians(d)); lo,hi=np.searchsorted(wd,[d-10/3600,d+10/3600]); p['wds']=[W[i][2] for i in range(lo,hi) if math.hypot((wr[i]-r)*math.cos(math.radians(d)),wd[i]-d)*3600<10]
    p['skp']=sorted(SK[a['source_id']]&SK[p['f']['source_id']])
json.dump(P,open('rdp/d.json','w')); print('in WDS within 10"',sum(bool(p['wds']) for p in P),'both on Skydex same file',sum(bool(p['skp']) for p in P),collections.Counter(f for p in P for f in p['skp']).most_common(8))
