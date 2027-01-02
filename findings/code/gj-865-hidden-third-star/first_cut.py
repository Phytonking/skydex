import json,math,numpy as np
D=json.load(open('hvy/a.json')); G=D['G']; F=lambda x:float(x) if x not in(None,'','None') else float('nan')
T=np.array([(4.0,1.10),(4.6,1.0),(5.5,.88),(6.3,.78),(7.0,.70),(7.6,.64),(8.2,.58),(8.9,.50),(9.5,.43),(10.1,.36),(10.8,.28),(11.6,.20),(12.3,.16),(13.3,.12),(14.5,.10),(16,.08)])
mas=lambda g:float(np.interp(g,T[:,0],T[:,1])); O=[]
print([k for k in D['R'][0] if 'acc' in k])
for r in D['R']:
    a,b=G.get(str(r['source_id'])),G.get(str(r['source_id_secondary']))
    if not a or not b: continue
    p=F(r['parallax'])
    if not p>6.5: continue
    A=np.array([F(r['acceleration_ra_primary']),F(r['acceleration_dec_primary'])]); Dd=np.array([F(r['acceleration_ra_diff']),F(r['acceleration_dec_diff'])]); B=A+Dd
    na,nb=np.hypot(*A),np.hypot(*B); f=na/(na+nb)
    e=lambda k:F(r.get(k+'_error')); ea=np.hypot(e('acceleration_ra_primary'),e('acceleration_dec_primary'))/2**.5; ed=np.hypot(e('acceleration_ra_diff'),e('acceleration_dec_diff'))/2**.5
    ef=math.hypot(ea/(na+nb),f*ed/(na+nb)); opp=math.degrees(math.acos(np.clip(A@B/na/nb,-1,1)))
    ga,gb=F(a['phot_g_mean_mag']),F(b['phot_g_mean_mag']); M=lambda g:g+5*math.log10(p)-10
    if not(4<M(ga)<16 and 4<M(gb)<16): continue
    off=F(r['radius_vector_acceleration_angle']); x=mas(M(gb))/(mas(M(ga))+mas(M(gb))); es=.07*2**.5*x*(1-x)
    O.append(dict(a=str(r['source_id']),b=str(r['source_id_secondary']),p=p,sep=F(r['separation']),ga=ga,gb=gb,Ma=M(ga),Mb=M(gb),f=f,ef=ef,x=x,z=(f-x)/math.hypot(ef,es),opp=opp,off=off,mt=F(r['total_mass_from_separation_au']),me=mas(M(ga))+mas(M(gb)),t=r['solution_type'][12:],fe=F(r['fractional_mass_from_acceleration']),bl=abs(F(a['b'])),ca=F(a['phot_bp_mean_mag'])-F(a['phot_rp_mean_mag'])))
C=[o for o in O if o['opp']>155 and min(o['off'],180-o['off'])<25 and o['ef']<.04]
print(len(O),len(C),'z hist',np.histogram([o['z'] for o in C],[-99,-6,-4,-3,-2,-1,0,1,2,3,4,6,99])[0],'med',np.median([o['z'] for o in C]))
# put as fainter star heavy / brighter star heavy
for o in C:
    s=1 if o['gb']>=o['ga'] else -1; o['zf']=o['z']*s; o['ff']=o['f'] if s>0 else 1-o['f']; o['xf']=o['x'] if s>0 else 1-o['x']
H=[o for o in C if o['zf']>4 and (o['ff']-.5)/o['ef']>3]; L=[o for o in C if o['zf']<-4]
print('faint heavy',len(H),'bright heavy',len(L)); json.dump(dict(H=H,L=L,C=C),open('hvy/b.json','w'))
for nm,S in(('FAINT HEAVY',H),('BRIGHT HEAVY',L)):
    print(nm)
    for o in sorted(S,key=lambda o:-o['p'])[:60]: print(o['a'],o['b'],f"{1000/o['p']:.0f}pc {o['sep']:.0f}mas G{o['ga']:.1f}/{o['gb']:.1f} M{o['Ma']:.1f}/{o['Mb']:.1f} share {o['ff']:.3f}+-{o['ef']:.3f} exp {o['xf']:.3f} z{o['zf']:.1f} opp{o['opp']:.0f} off{o['off']:.0f} Mmin {o['mt']:.2f} exp {o['me']:.2f} {o['t']}")
