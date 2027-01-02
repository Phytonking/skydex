import sys,json,os; sys.path[:0]=['lib','wgh','hvy']; import csv,math,numpy as np,orbit as O; csv.field_size_limit(10**9); from c import fit
from concurrent.futures import ProcessPoolExecutor as X
B=json.load(open('hvy/b.json'))['C']; Q=[o for o in B if o['mt']<2.2*o['me'] and o['ef']<.04 and o['sep']<1200]
T=json.load(open('hvy/a.json')); R={(str(r['source_id']),str(r['source_id_secondary'])):r for r in T['R']}
cen={x for l in csv.DictReader(open('hvy/census480.csv')) for x in(l['sid1'],l['sid2'])}
TT=np.array([(4.0,1.10),(4.6,1.0),(5.5,.88),(6.3,.78),(7.0,.70),(7.6,.64),(8.2,.58),(8.9,.50),(9.5,.43),(10.1,.36),(10.8,.28),(11.6,.20),(12.3,.16),(13.3,.12),(14.5,.10),(16,.08)]); mas=lambda g:float(np.interp(g,TT[:,0],TT[:,1]))
def rows(i):
    for d in('wgh/ep','hvy/ep'):
        p=f'{d}/{i}_EPOCH_ASTROMETRY.csv'
        if os.path.exists(p): return list(csv.DictReader(open(p)))
def one(o):
    r=R[(o['a'],o['b'])]; A=[]; gm=[]
    dx=np.array([float(r['ra_diff'])*3.6e6*math.cos(math.radians(float(r['dec_primary']))),float(r['dec_diff'])*3.6e6])
    if abs(np.hypot(*dx)/float(r['separation'])-1)>.1: dx=np.array([float(r['ra_diff']),float(r['dec_diff'])])*3.6e6
    u=dx/np.hypot(*dx); out={}
    try:
        for i in(o['a'],o['b']):
            w=rows(i); g=[float(x['g_mag']) for x in w if x['g_mag'].strip()]; gm.append((float(np.median(g)),1.4826*float(np.median(np.abs(np.array(g)-np.median(g)))),len(g)) if g else (float('nan'),0,0))
            d=O.reduce_epochs(w); A.append([fit(d,k)+(len(d['t']),) for k in(2,3)])
    except Exception as e: return dict(err=str(e)[:60],gm=gm)
    for j,k in enumerate((2,3)):
        (c1,C1,f1,r1,n1),(c2,C2,f2,r2,n2)=A[0][j],A[1][j]; a=2*c1[5:7]@u; b=-2*c2[5:7]@u; s1=2*math.sqrt(u@C1[5:7,5:7]@u); s2=2*math.sqrt(u@C2[5:7,5:7]@u)
        out[k]=dict(f=a/(a+b),ef=math.hypot(b*s1,a*s2)/(a+b)**2,a=a,b=b,r1=r1,r2=r2,n1=n1,n2=n2)
    return dict(gm=gm,**{str(k):v for k,v in out.items()})
if __name__=='__main__':
    with X() as x: Z=list(x.map(one,Q,chunksize=4))
    for o,z in zip(Q,Z):
        o['own']=z; o['cen']=o['a'] in cen or o['b'] in cen; o['known']=o['cen']
        if '2' in z:
            k='3' if o['t'][0]=='J' else '2'; w=z[k]; o['fo'],o['efo'],o['rm']=w['f'],w['ef'],max(w['r1'],w['r2']); o['n']=(w['n1'],w['n2'])
            M=lambda g:g+5*math.log10(o['p'])-10; ga,gb=z['gm'][0][0],z['gm'][1][0]; o['gv']=(ga,gb); o['xv']=mas(M(gb))/(mas(M(ga))+mas(M(gb))) if ga==ga and gb==gb else None
    G=[o for o in Q if 'fo' in o and o['efo']<.03 and o['rm']<1.5 and abs(o['fo']-o['f'])<.04 and o['xv']]
    d=np.array([o['fo']-o['x'] for o in G]); e=np.array([o['efo'] for o in G]); core=np.abs(d-np.median(d))<.08; sc=math.sqrt(max((1.4826*np.median(np.abs(d-np.median(d))))**2-np.median(e)**2,0)); print('pairs',len(Q),'fit ok',len(G),'median offset',np.median(d),'scatter',sc)
    dv=np.array([o['xv']-o['x'] for o in G]); print('visit G vs catalogue G change of expected share: median',np.median(dv),'68%',np.percentile(np.abs(dv),68))
    for lo,hi in((4,7),(7,9),(9,10),(10,11),(11,12),(12,14)):
        q=[o['fo']-o['x'] for o in G if lo<=o['Mb']<hi]; print('Mb',lo,hi,len(q),np.round(np.percentile(q,[16,50,84]),3) if q else '')
    S=[]
    for o in G:
        o['zo']=(o['fo']-o['x'])/math.hypot(o['efo'],sc); o['ze']=(o['f']-o['x'])/math.hypot(o['ef'],sc); o['zv']=(o['fo']-o['xv'])/math.hypot(o['efo'],sc)
        if min(map(abs,(o['zo'],o['ze'],o['zv'])))>4 and o['zo']*o['ze']>0 and o['zo']*o['zv']>0: S.append(o)
    json.dump(dict(Q=Q,S=S,sc=sc),open('hvy/f.json','w'))
    print('pass',len(S),'in census',sum(o['cen'] for o in S))
    for o in sorted(S,key=lambda o:-o['p']):
        mA,mB=o['mt']*(1-o['f']),o['mt']*o['f']; print('C' if o['cen'] else ' ',o['a'],o['b'],f"{1000/o['p']:.0f}pc {o['sep']:.0f}mas M{o['Ma']:.1f}/{o['Mb']:.1f} G {o['ga']:.2f}/{o['gb']:.2f} visits {o['gv'][0]:.2f}/{o['gv'][1]:.2f} own {o['fo']:.3f}+-{o['efo']:.3f} ESA {o['f']:.3f} exp {o['x']:.3f} z {o['zo']:.1f} {o['ze']:.1f} {o['zv']:.1f} min {mA:.2f}/{mB:.2f} exp {mas(o['Ma']):.2f}/{mas(o['Mb']):.2f} {o['t'][:1]} n{o['n']} rms{o['rm']:.2f}")
