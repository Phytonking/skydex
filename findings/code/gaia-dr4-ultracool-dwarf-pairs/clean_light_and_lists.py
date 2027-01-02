# clean, chance control with the same cuts, light test, and lists of known objects
import json,sys,math,re,csv,collections,subprocess,time,importlib.util,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('ucb/b.json')); n=collections.Counter(start=len(P)); K=[]
for p in P:
    u=[bool(x and x['unreliable']) for x in p['fl']]; p['u']=u
    if all(u): n['both flagged']+=1; continue
    if F(p['a'],'bp_rp')!=F(p['a'],'bp_rp') and F(p['f'],'bp_rp')!=F(p['f'],'bp_rp'): n['no colour']+=1; continue
    K.append(p)
print(n,len(K)); ids=[p[k]['source_id'] for p in K for k in 'af']
# single-star colour to light relation, redder sample than before
S=[r for lo in(20,120,140,180,200,220,320) for r in aq(f"select bp_rp,phot_g_mean_flux,phot_bp_mean_flux,phot_rp_mean_flux from gaiadr4.gaia_source where parallax>9.3 and parallax_over_error>30 and ra between {lo} and {lo+18} and bp_rp>3.2 and ruwe<1.2 and ipd_frac_multi_peak=0 and phot_g_mean_mag<19.5")]
c=np.array([F(r,'bp_rp') for r in S]); y=np.array([(F(r,'phot_bp_mean_flux')+F(r,'phot_rp_mean_flux'))/F(r,'phot_g_mean_flux') for r in S]); m=np.isfinite(y); c,y=c[m],y[m]
for _ in range(5): k=np.polyfit(c,y,2); d=y/np.polyval(k,c)-1; s=1.48*np.median(abs(d)); g=abs(d)<4*s; c,y=c[g],y[g]
print('singles',len(c),'scatter',round(s,3),'colour range',c.min(),c.max())
R={r['source_id']:r for i in range(0,len(ids),200) for r in aq("select source_id,phot_g_mean_flux,phot_bp_mean_flux,phot_rp_mean_flux from gaiadr4.gaia_source where source_id in ("+','.join(ids[i:i+200])+")")}
# WDS
W=[]
for l in open('refs/wds/w.txt',errors='replace'):
    m=re.search(r'(\d\d)(\d\d)(\d\d\.\d*)([+-])(\d\d)(\d\d)(\d\d\.?\d*)\s*$',l[112:])
    if m: h=m.groups(); W.append(((int(h[0])+int(h[1])/60+float(h[2])/3600)*15,(1 if h[3]=='+' else -1)*(int(h[4])+int(h[5])/60+float(h[6])/3600),l[:60].strip()))
wa=np.array([w[:2] for w in W])
U=[r for r in csv.DictReader(open('bd/ucs/main.csv')) if r['ra_j2000_formula'] not in('','null')]; ua=np.array([(float(r['ra_j2000_formula']),float(r['dec_j2000_formula'])) for r in U])
exec(open('nbr/d.py').read().split("N=json.load")[0])
SK=collections.defaultdict(set); al=set(ids)|{str(x.get('source_id')) for p in K for x in p['m'] if x.get('source_id')}; open('ucb/ids.tmp','w').write('\n'.join(al)); subprocess.run(['git','-C','../skydex','fetch','-q','upstream'])
for l in subprocess.run(['git','-C','../skydex','grep','-o','-F','-f','../gaia-hunt/ucb/ids.tmp','upstream/main','--','findings'],capture_output=True,text=True).stdout.split('\n'):
    if l.count(':')>=2: _,f,i=l.split(':')[:3]; SK[i].add(f.replace('findings/',''))
for p in K:
    a=p['a']; d=F(a,'dec')-17.5*F(a,'pmdec')/3.6e6; r=F(a,'ra')-17.5*F(a,'pmra')/3.6e6/math.cos(math.radians(d)); p['j']=(r,d)
    near=lambda A,R:[i for i in np.where(abs(A[:,1]-d)<R/3600)[0] if math.hypot(((A[i,0]-r+180)%360-180)*math.cos(math.radians(d)),A[i,1]-d)*3600<R]
    p['wds']=[W[i][2] for i in near(wa,15)]; p['ucs']=[{q:U[i][q] for q in('name','spt_opt_formula','spt_ir_formula','multiplesystem_unresolved_in_this_table','multiplesystem_resolved_in_this_table','has_higher_mass_companion','sep_companion') if q in U[i]} for i in near(ua,10)]
    h=R[a['source_id']]; cc=F(a,'bp_rp'); p['want']=10**(-.4*(F(p['f'],'phot_g_mean_mag')-F(a,'phot_g_mean_mag'))); p['xa']=(F(h,'phot_bp_mean_flux')+F(h,'phot_rp_mean_flux'))/F(h,'phot_g_mean_flux')/np.polyval(k,min(max(cc,3.2),5))-1
    p['sk']=sorted(SK[a['source_id']]|SK[p['f']['source_id']]|set().union(*[SK[str(x.get('source_id'))] for x in p['m']]))
    for t in range(4):
        z=tap(f"select main_id,otype,sp_type,nbref,ra,dec from basic where contains(point('ICRS',ra,dec),circle('ICRS',{r:.6f},{d:.6f},0.003))=1")
        if not(z and 'ERR' in z[0]): break
        time.sleep(2)
    p['sim']=[(x.get('main_id'),x.get('otype'),x.get('sp_type'),x.get('nbref')) for x in z]
json.dump(K,open('ucb/c.json','w'))
print('UCS',sum(bool(p['ucs']) for p in K),'WDS',sum(bool(p['wds']) for p in K),'Skydex',sum(bool(p['sk']) for p in K),'SIMBAD',sum(bool(p['sim']) for p in K))
for p in sorted(K,key=lambda p:(p['eb'] or p['sh'],p['res'],-p['plx'])):
    t='EB' if p['eb'] else 'SH' if p['sh'] else ''
    print(p['a']['source_id'],f"{1000/p['plx']:.0f}pc {p['sep']:.2f}\" M{p['MA']:.1f}/{p['MF']:.1f} light{p['xa']/p['want']:.2f} ({p['xa']:.2f}/{p['want']:.2f})",t,'RES' if p['res'] else '','U' if any(p['u']) else '',p['sim'],'|W',[w[10:30] for w in p['wds']],'|U',[tuple(u.values()) for u in p['ucs']],'|S',p['sk'])
# control with the same cuts
s=importlib.util.spec_from_file_location('a','rdp/a.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); from flags import flags
def sel(P): return [x for x in P if m.MG[x[0]]>14.3 and x[5]<42.1*math.sqrt(.2/x[4])+3*x[6] and not(F(m.A[x[0]],'bp_rp')!=F(m.A[x[0]],'bp_rp') and F(m.A[x[1]],'bp_rp')!=F(m.A[x[1]],'bp_rp'))]
for d in((30,0),(0,30),(60,0),(0,60),(45,45),(45,-45)):
    L=sel(m.pairs(*d)); f=flags([m.A[x[i]]['source_id'] for x in L for i in(0,1)]) if L else {}; L=[x for x in L if not all((f.get(m.A[x[i]]['source_id']) or {}).get('unreliable') for i in(0,1))]; print('control',d,len(L),[(round(x[2],1),round(x[3])) for x in L])
