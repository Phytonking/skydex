import json,sys,math,csv,re,numpy as np; sys.path[:0]=['lib','wob','hvy']; import orbit as O; from f import mass
H={h['id']:h for h in json.load(open('tri/h.json'))}; Q={q['id']:q for q in json.load(open('tri/light.json'))}; S={s['source_id']:s for s in json.load(open('tri/src.json'))}; sim=json.load(open('tri/sim.json')); rng=np.random.default_rng(1); out=[]
TT=([3.0,4.0,4.6,5.5,6.3,7.0,7.6,8.2,8.9,9.5,10.1,10.8,11.6,12.3,13.3,14.5,16],[1.3,1.10,1.0,.88,.78,.70,.64,.58,.50,.43,.36,.28,.20,.16,.12,.10,.08])
def MG(m): return float(np.interp(m,[.1,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.1,1.2,1.35],[14.5,11.9,10.7,9.7,8.7,7.6,6.7,6.0,5.4,4.75,4.2,3.8,3.3]))
def name(i):
    x=sim[i]; L=[l.split('|') for l in x.split('\n') if re.match(r'^\d+\s*\|',l)]
    if L: n=sorted([(l[3].strip()!='**','Gaia' in l[2],l[2].strip()) for l in L]); return re.sub(r'\s+',' ',n[0][2])
    m=re.search(r'Object (.*?)\s+---',x); return re.sub(r'\s+',' ',m.group(1).strip()) if m else ''
for i in open('tri/fin.txt').read().split():
    h,q=H[i],Q[i]; f,b=h['free'],h['dark']; h['M']=h['G']+5*math.log10(f['plx'])-10; h['m']=float(np.interp(h['M'],*TT)); h['m2f']=mass(f['a']/f['q'],f['P'],f['plx'],h['m']); x=np.array(f['x']); C=np.array(f['C']); D=[]
    try: sm=rng.multivariate_normal(x,(C+C.T)/2,400,check_valid='ignore')
    except Exception: sm=[]
    for y in sm:
        if not(.1<y[13]<2) or y[5]<=0: continue
        y[1]=min(max(y[1],0),.97); a,inc=O.campbell(*y[8:12]); D.append((mass(a/y[13],math.exp(y[0]),y[5],h['m']*rng.normal(1,.07)),math.exp(y[0]),y[1]))
    D=np.array(D,float); m=np.nanpercentile(D[:,0],[16,84]) if len(D)>50 else(np.nan,np.nan); m2=h['m2f']; fl=10**(-.4*(MG(m2)-h['M'])) ; B=m2/(m2+h['m']); qe=1-(fl/(1+fl))/B if m2<h['m']*.98 else np.nan
    out.append(dict(name=name(i),gaia_dr4=i,neighbour_gaia_dr4=h['mate'],ra_deg=round(float(S[i]['ra']),6),dec_deg=round(float(S[i]['dec']),6),g_mag=round(h['G'],2),distance_pc=round(1000/f['plx']),neighbour_arcsec=round(q['sepq'],2),star_mass_assumed=round(h['m'],2),neighbour_parallax_mas=round(float(S[h['mate']]['parallax']),2),fitted_parallax_mas=round(f['plx'],2),gaia_parallax_mas=round(h['p'],2),period_yr=round(f['P'],3),period_err=round(f['eP'],3),eccentricity=round(f['e'],2),inclination_deg=round(f['inc']),velocity_half_swing_km_s=round(f['K'],1),companion_mass=round(m2,2),mass_low=round(m[0],2),mass_high=round(m[1],2),light_test_q=round(f['q'],2),light_test_err=round(f['eq'],2),q_if_normal_star=round(qe,2),n_velocities=h['nv'],chi2_constant_velocity=round(h['c0']),chi2_orbit_velocity=round(f['cz']),n_positions=h['nvis'],chi2_orbit_position=round(f['cr']),chi2_gap_next_period=round(min(h['dalt'],9999)),period_quality='firm' if f['eP']/f['P']<.1 and m[0]<=m2<=m[1] else 'loose',earlier_listing='exopo.st DR4GT5' if 'DR4GT5' in h['exo'] else ''))
out.sort(key=lambda r:r['period_yr']); w=csv.DictWriter(open('tri/table.csv','w'),list(out[0])); w.writeheader(); w.writerows(out)
for r in out: print(r['gaia_dr4'],r['name'],*[r[k] for k in('distance_pc','period_yr','period_err','eccentricity','companion_mass','mass_low','mass_high','light_test_q','light_test_err','q_if_normal_star','period_quality','earlier_listing')],'<<DARK' if (r['light_test_q']-r['q_if_normal_star'])/r['light_test_err']>2 else '')
