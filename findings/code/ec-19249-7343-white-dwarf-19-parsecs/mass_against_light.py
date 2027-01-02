import json,math,numpy as np
L=json.load(open('wgh/c.json')); G=[6.5,7.3,8.2,8.9,9.5,10.5,11.2,11.9,12.4,13.3,14.4,15.2,16.5,18.5]; Ms=[.72,.64,.57,.49,.41,.32,.23,.165,.145,.12,.1,.089,.078,.07]
mass=lambda x:float(np.interp(x,G,Ms))*1047.6
rows=[]
for o in L:
    for k,j in(('a','f'),('f','a')):
        q=o['r'][k]
        if not q or q['sig']<8 or abs(q['da'])>max(12,3*q['spa']) or abs(q['da'])>30: continue
        e=mass(o['MF'] if k=='a' else o['MA']); rows.append((q['mother']/e,q['em']/e,k,o,q,e))
for nm,f in(('not ESA',lambda o:not o['res']),('ESA',lambda o:o['res'])):
    for k in 'af':
        v=[r[0] for r in rows if f(r[3]) and r[2]==k]; print(nm,'pull on',k,len(v),'ratio lower mass / expected',np.percentile(v,[5,16,50,84,95,100]).round(2))
for r in sorted(rows,key=lambda r:-r[0])[:45]:
    o,q=r[3],r[4]; A,B=o['a'],o['f']
    print(f"{r[0]:.2f}+-{r[1]:.2f} on {r[2]}",A['source_id'],B['source_id'],f"{1000/o['plx']:.0f}pc {o['sep']:.2f}\" {o['au']:.0f}au M{o['MA']:.1f}/{o['MF']:.1f} col {A['bp_rp']}/{B['bp_rp']} ruwe {A['ruwe']}/{B['ruwe']} acc {q['acc']:.2f} da {q['da']:.0f}+-{q['spa']:.0f} m>{q['mother']:.0f}+-{q['em']:.0f} exp {r[5]:.0f} fl {q['fl']:.1f} n{q['n']} plx {q['plx']:.1f}/{float(A['parallax']):.1f}",o['res'][1] if o['res'] else '-')
