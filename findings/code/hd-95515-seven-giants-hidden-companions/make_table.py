import json,math,sys,csv,numpy as np; sys.path[:0]=['lib','wob','hvy','tr4']; import importlib.util as U; _s=U.spec_from_file_location('tri_h','tr4/h.py'); h0=U.module_from_spec(_s); sys.modules['tri_h']=h0; _s.loader.exec_module(h0)
from f import mass,rvshape; O=h0.O
H={h['id']:h for h in json.load(open('tr4/h.json'))}; S={s['source_id']:s for s in json.load(open('tr4/src.json'))}; r=np.random.default_rng(1); R=[]
N={'733143156421706240':'HD 95515','5667836931989314688':'HD 89580','406107407156258304':'HD 232528','3641883433783093248':'BD-04 3710','1759392606453245312':'HD 203066','1009510386226173056':'BD+44 1831','3261308065311360128':'HD 21517'}
for i,n in N.items():
    h=H[i]; o=dict(name=n,gaia_dr4=i,neighbour_gaia_dr4=h['mate'],ra_deg=S[i]['ra'][:11],dec_deg=S[i]['dec'][:11],g_mag=round(h['G'],2),neighbour_parallax_mas=S[h['mate']]['parallax'][:6],gaia_parallax_mas=round(h['p'],2),fitted_parallax_mas=round(h['dark']['plx'],2))
    for nm in('dark','free'):
        d=h[nm]; X=np.array(d['x']); C=np.array(d['C']); D=[]
        for y in r.multivariate_normal(X,(C+C.T)/2,600,check_valid='ignore'):
            if nm=='dark': y[13]=1
            if not .2<y[13]<2: continue
            a,inc=O.campbell(*y[8:12]); D.append((mass(a/y[13],math.exp(y[0]),y[5],max(r.normal(1.5,.25),.9)),math.exp(y[0]),y[1]))
        q=np.nanpercentile(np.array(D,float),[2.5,50,97.5],axis=0)
        for k,j in(('companion_mass',0),)+((('period_yr',1),('eccentricity',2)) if nm=='dark' else ()):
            for s,v in zip(('_low','','_high'),q[:,j]): o[f"{k}{'_if_dark' if nm=='dark' and j==0 else '_light_free' if j==0 else ''}{s}"]=round(float(v),4 if j==1 else 2)
    f=h['free']; o.update(light_test_q=round(f['q'],2),light_test_err=round(f['eq'],2),velocity_half_swing_km_s=round(h['dark']['K'],1),n_velocities=h['nv'],chi2_constant_velocity=round(h['c0']),chi2_orbit_velocity=round(h['free']['cz']),n_positions=h['nvis'],chi2_orbit_position=round(h['free']['cr'])); R.append(o); print(*o.values())
D='findings/code/hd-95515-seven-giants-hidden-companions/'; import os,shutil; os.makedirs(D,exist_ok=True)
w=csv.DictWriter(open(D+'seven_stars.csv','w'),list(R[0])); w.writeheader(); w.writerows(R)
for a,b in(('tr4/c.py','pick_stars.py'),('tr4/predict.py','predict_velocities.py'),('tr4/h.py','joint_fit.py'),('tr4/light.py','neighbour_light_test.py'),('tr4/ctl.py','shuffled_velocity_control.py'),('tr4/ctl.log','shuffled_velocity_control.txt'),('tr4/p.py','make_table.py'),('wob/f.py','mass_and_velocity_functions.py'),('wob/b.py','orbit_search_functions.py'),('hvy/orbit.py' if os.path.exists('hvy/orbit.py') else 'lib/orbit.py','orbit.py')): shutil.copy(a,D+b)
t=open(D+'make_table.py').read().replace('',''); open(D+'make_table.py','w').write(t)
i='733143156421706240'; f=H[i]['dark']; X=np.array(f['x']); m=lambda t:float(X[12]+f['K']*f['sg']*rvshape(np.array([t]),f['P'],f['e'],f['T'],X[8:12])[0]); c=csv.writer(open(D+'chart.csv','w')); c.writerow(['phase','velocity_km_s','group'])
for t,v,e in h0.rv(i): c.writerow([round((t-f['T'])/f['P']%1,4),round(v,2),'Gaia visits'])
for u in np.linspace(0,1,81): c.writerow([round(float(u),4),round(m(f['T']+u*f['P']),2),'Orbit'])
