import json,sys,math,numpy as np,collections; sys.path.insert(0,'lib'); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as X
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
S=[r for lo in(30,150,210,330) for r in aq(f"select bp_rp,phot_g_mean_mag,phot_g_mean_flux,phot_bp_mean_flux,phot_rp_mean_flux from gaiadr4.gaia_source where parallax>9.3 and parallax_over_error>30 and ra between {lo} and {lo+8} and bp_rp>1.4 and ruwe<1.15 and ipd_frac_multi_peak=0 and phot_g_mean_mag<18.5")]
c=np.array([F(r,'bp_rp') for r in S]); y=np.array([(F(r,'phot_bp_mean_flux')+F(r,'phot_rp_mean_flux'))/F(r,'phot_g_mean_flux') for r in S]); m=np.isfinite(y); c,y=c[m],y[m]
for _ in range(4): k=np.polyfit(c,y,4); d=y/np.polyval(k,c)-1; s=1.48*np.median(abs(d)); g=abs(d)<4*s; c,y=c[g],y[g]
print('singles',len(c),'scatter',s)
def X_(h): 
    bp=-2.5*math.log10(F(h,'phot_bp_mean_flux'))+2.5*0 if F(h,'phot_bp_mean_flux')>0 else float('nan'); return None
def ex(r,h): cc=F(r,'bp_rp'); return (F(h,'phot_bp_mean_flux')+F(h,'phot_rp_mean_flux'))/F(h,'phot_g_mean_flux')/np.polyval(k,min(cc,4.6))-1 if cc==cc else float('nan')
P=json.load(open('rdp/d.json'))
def val(L):
    o=[]
    for p in L:
        dG=F(p['f'],'phot_g_mean_mag')-F(p['a'],'phot_g_mean_mag'); p['xa']=ex(p['a'],p['ph'][0]); p['want']=10**(-.4*dG); o.append(p['xa']/p['want'])
    return np.array(o)
V=val(P); se=np.array([p['sep'] for p in P])
# ESA pairs as a control
B=[p for p in json.load(open('rdp/b.json')) if p['res']]; import random; random.seed(3); B=random.sample(B,700); ids=[p['a']['source_id'] for p in B]; R={}
for i in range(0,len(ids),250):
    for r in aq("select source_id,phot_g_mean_flux,phot_bp_mean_flux,phot_rp_mean_flux from gaiadr4.gaia_source where source_id in ("+','.join(ids[i:i+250])+")"): R[r['source_id']]=dict(r)
for p in B: p['ph']=[R.get(p['a']['source_id'])]
VB=val(B); sb=np.array([p['sep'] for p in B])
for lo,hi in((.15,.25),(.25,.4),(.4,.65),(.65,1),(1,1.5),(1.5,3)):
    a=V[(se>=lo)&(se<hi)]; b=VB[(sb>=lo)&(sb<hi)]; print(lo,hi,'new',len(a),'nan',np.isnan(a).sum(),np.round(np.nanpercentile(a,[5,16,50,84,95]),2),'ESA',len(b),np.round(np.nanpercentile(b,[5,16,50,84,95]),2) if len(b)>3 else '')
json.dump(P,open('rdp/e.json','w'))
import csv
with open('rdp/control.csv','w') as fh:
    w=csv.writer(fh); w.writerow(['want','seen','sep']); [w.writerow([round(p['want'],3),round(p['xa'],3),round(p['sep'],2)]) for p in B if p['xa']==p['xa'] and .4<p['sep']<1.5]
