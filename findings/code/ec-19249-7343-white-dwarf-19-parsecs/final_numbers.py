import numpy as np,json,csv
for n in('ns','sp'):
    R=np.load(f'wgh/post_{n}.npy'); w=np.exp(-.5*((R[:,8]-.31)/.05)**2); i=np.random.default_rng(1).choice(len(R),20000,p=w/w.sum()); print(n,len(R),'eff',round(w.sum()**2/(w**2).sum()))
    for nm,k in(('P',0),('e',1),('a',4),('incl',5),('M_B',7),('M_A',8)): print('  ',nm,np.percentile(R[:,k],[2.5,16,50,84,97.5]).round(2),'with M_A prior',np.percentile(R[i,k],[2.5,16,50,84,97.5]).round(2))
    print('   min M_B',R[:,7].min().round(3),'P(<.3)',np.mean(R[:,7]<.3))
L=json.load(open('wgh/c.json')); rows=[]
for o in L:
    q=o['r']['a']
    if not q or q['sig']<8 or abs(q['da'])>max(12,3*q['spa']) or abs(q['da'])>30: continue
    rows.append(('EC 19249-7343' if o['a']['source_id']=='6415630939116638464' else 'Other close pairs',round(o['MF'],2),round(q['mother']/1047.6,3),o['a']['source_id'],o['f']['source_id'],round(1000/o['plx'],1),round(o['sep'],3),round(q['acc'],2),round(q['acc']/q['sig'],2),round(q['da'],1),round(q['em']/1047.6,3),(o['res'] or ['',''])[1]))
G=[7.3,8.2,8.9,9.5,10.5,11.2,11.9,12.4,13.3,14.4,15.2]; M=[.64,.57,.49,.41,.32,.23,.165,.145,.12,.1,.089]
with open('wgh/chart.csv','w') as h:
    w=csv.writer(h); w.writerow(['group','companion_abs_G','minimum_mass_Msun']); [w.writerow(r[:3]) for r in sorted(rows)]; [w.writerow(['Mass expected for a red dwarf',a,b]) for a,b in zip(G,M)]
with open('wgh/pulls.csv','w') as h: w=csv.writer(h); w.writerow('group companion_abs_G minimum_mass_Msun source_id companion_id distance_pc separation_arcsec pull_mas_yr2 pull_error angle_to_companion_deg mass_error esa_solution'.split()); w.writerows(sorted(rows))
print(len(rows),sum(not r[-1] for r in rows))
