"""White dwarf test. BP/RP of the brighter star takes in both stars (3.5 x 2.1 arcsec windows). A white dwarf would make BP-RP bluer."""
import json,math,numpy as np
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
C=json.load(open('cuc/c.json')); P=json.load(open('cuc/e.json')); M=np.array([[F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10,F(r,'bp_rp'),F(r,'ruwe')] for r in C]); W=json.load(open('cwd/wd.json'))
red=M[(M[:,1]>1.8)&(M[:,2]<1.2)]
def seq(m,w=.15):
    k=abs(red[:,0]-m)<w; x=red[k,1]
    for _ in range(3): md=np.median(x); s=1.48*np.median(abs(x-md)); x=x[abs(x-md)<4*s]
    return md,s
# cold white dwarfs: BP-G and G-RP against M_G
w=np.array([[r['MG'],F(r,'phot_bp_mean_mag')-F(r,'phot_g_mean_mag'),F(r,'phot_g_mean_mag')-F(r,'phot_rp_mean_mag')] for r in W]); w=w[np.isfinite(w).all(1)]; C2=np.array(json.load(open('cwd/dr4.json')) and [[F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10,F(r,'phot_bp_mean_mag')-F(r,'phot_g_mean_mag'),F(r,'phot_g_mean_mag')-F(r,'phot_rp_mean_mag')] for r in json.load(open('cwd/dr4.json')) if F(r,'bp_rp')<1.7]); w=np.vstack([w,C2])
mk=np.array([[F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10,F(r,'bp_rp'),F(r,'phot_bp_mean_mag')-F(r,'phot_g_mean_mag') if 'phot_bp_mean_mag' in r else np.nan] for r in json.load(open('cuc/a.json')) if F(r,'bp_rp')>2.5 and F(r,'ruwe')<1.2])
n=dict(ultracool=0,wd=0,unknown=0)
for p in P:
    a=p['a']; m=p['MA']; c=F(a,'bp_rp'); md,s=seq(m); s=max(s,.08); G=F(a,'phot_g_mean_mag'); cw=np.nan
    # flux split of the red dwarf: G-RP about 0.9+0.17*(BP-RP-2) for M dwarfs (fits DR3 colours), BP-G the rest
    def parts(cc): gr=float(np.interp(cc,[1.8,2.5,3,3.5,4,4.5,5],[.90,1.13,1.25,1.36,1.47,1.58,1.68])); return cc-gr,gr
    bg,gr=parts(md); k=abs(w[:,0]-p['MB'])<.25
    if k.sum()<5: k=abs(w[:,0]-16)<.5
    bw,rw=np.median(w[k,1]),np.median(w[k,2]); Gb=F(p['b'],'phot_g_mean_mag')
    bp=-2.5*math.log10(10**(-.4*(G+bg))+10**(-.4*(Gb+bw))); rp=-2.5*math.log10(10**(-.4*(G-gr))+10**(-.4*(Gb-rw))); cw=bp-rp
    nw=(c-cw)/s; nm=(c-md)/s; t='unknown'
    if c==c:
        if nw>3 and nm>-3: t='ultracool'
        elif nm<-3 and c<cw+2*s: t='wd'
        elif c<1.8: t='primary is a white dwarf'
    p['t']=t; p['c']=c; p['cexp']=md; p['cwd']=cw; p['s']=s
json.dump(P,open('cuc/f.json','w')); N=[p for p in P if not(p['eb'] or p['sk'] or p['ro'] or p['ga'])]; import collections; print(collections.Counter(p['t'] for p in P),collections.Counter(p['t'] for p in N))
for p in sorted(N,key=lambda p:-p['MB']): print(p['b']['source_id'],p['t'],f"MB{p['MB']:.1f} MA{p['MA']:.1f} sep{p['sep']:.2f} obs {p['c']:.2f} alone {p['cexp']:.2f} withWD {p['cwd']:.2f} s{p['s']:.2f}")
print('known white dwarf companions (Skydex list):'); 
for p in P:
    if any('beside-brighter' in f for f in p['sk']): print(p['b']['source_id'],p['t'],f"MB{p['MB']:.1f} MA{p['MA']:.1f} obs {p['c']:.2f} alone {p['cexp']:.2f} withWD {p['cwd']:.2f}")
