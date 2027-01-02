import json,csv,os,math,re,numpy as np; from scipy.optimize import brentq
def num(s): return float(s) if s not in('','nan',None) else float('nan')
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def rv(i):
    p=f'dk/rvc/{i}_EPOCH_PARAMETERS_RVS_SINGLE.csv'
    if not os.path.exists(p): return np.zeros((0,3))
    R={r['transit_id']:(float(r['obs_time_rv']),float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open(p)) if r['rv_validity_flag']=='true' and r['radial_velocity'] and r['radial_velocity_error']}
    return np.array(sorted(R.values())).reshape(-1,3)
rng=np.random.default_rng(5)
def one(j):
    R=rv(j['source_id'])
    if len(R)<8: return None
    t,v,s=R.T; s=np.hypot(s,.3); t0=num(j['t_periastron']); best=None
    def sol(P,e,T,w,inc,a,plx):
        K=29.785*a/plx/(P/365.25)*math.sin(math.radians(inc))/math.sqrt(1-e*e); E=kep(2*np.pi*((t-T)/P%1),e); nu=2*np.arctan2(math.sqrt(1+e)*np.sin(E/2),math.sqrt(1-e)*np.cos(E/2)); z=K*(np.cos(nu+math.radians(w))+e*math.cos(math.radians(w)))
        A=np.column_stack([np.ones_like(z),z])/s[:,None]; C=np.linalg.inv(A.T@A); x=C@(A.T@(v/s)); return float(np.sum((v/s-A@x)**2)),x,math.sqrt(C[1,1])
    f=lambda k:num(j[k]); E0=dict(P=f('period'),e=min(f('eccentricity'),.97),w=f('arg_periastron'),inc=f('inclination'),a=f('semi_major_axis'),plx=f('parallax'))
    for ep in(EP,):  # epoch zero of t_periastron
        c,x,se=sol(E0['P'],E0['e'],t0+ep,E0['w'],E0['inc'],E0['a'],E0['plx'])
    # spread from ESA's own errors
    D=[]
    for _ in range(200):
        r=lambda k,s:E0[k]+rng.normal()*(num(j[s]) if num(j[s])==num(j[s]) else 0)
        try: D.append(sol(r('P','period_error'),min(max(r('e','eccentricity_error'),0),.97),t0+EP,E0['w'],E0['inc'],r('a','semi_major_axis_error'),r('plx','parallax_error'))[1][1])
        except Exception: pass
    w=1/s**2; c0=float(np.sum(w*(v-np.sum(w*v)/w.sum())**2)); return dict(n=len(t),c0=c0,c=c,amp=float(x[1]),samp=math.hypot(se,float(np.std(D))),vs=float(x[0]))
S=[j for j in json.load(open('dk/b.json')) if not(j['sky'] or j['lit'])]
EP=2738.5
def go(j):
    try: x=one(j)
    except Exception: return None
    return dict(j,**x) if x else None
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as X
    with X(3) as p: R=[r for r in p.map(go,S,chunksize=10) if r]
    MG=lambda m:float(np.interp(m,[.1,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.1,1.2,1.35],[14.5,11.9,10.7,9.7,8.7,7.6,6.7,6.0,5.4,4.75,4.2,3.8,3.3]))
    for r in R:
        r['amp']=abs(r['amp'])   # positions alone cannot tell which half of the orbit is approaching
        r['chin']=r['c']/max(r['n']-2,1); r['samp']*=math.sqrt(max(r['chin'],1)); fl=2*10**(-.4*(MG(r['m2']/2)-r['M'])); B=r['m2']/(r['m1']+r['m2']); r['amp_pair']=1/(1-fl/(1+fl)/B) if fl/(1+fl)<B*.95 else 9.
        r['dark_sig']=(r['amp_pair']-r['amp'])/r['samp']
    json.dump(R,open('dk/d.json','w')); print('fitted',len(R),'median amp %.3f'%np.median([r['amp'] for r in R]))
    G=[r for r in R if r['samp']<.12 and r['chin']<2.5]; print('precise',len(G),'amp quantiles',np.round(np.percentile([r['amp'] for r in G],[5,16,50,84,95]),3),'pred pair amp median',np.median([r['amp_pair'] for r in G]))
    D=[r for r in G if abs(r['amp']-1)<2.5*r['samp'] and r['dark_sig']>3 and r['c0']-r['c']>50]; print('dark: pair of red dwarfs excluded at 3 sigma',len(D))
    for r in sorted(D,key=lambda r:-r['m2'])[:70]: print(r['source_id'],f"{1000/float(r['parallax']):.0f}pc G{float(r['phot_g_mean_mag']):.1f} M{r['M']:.1f} ov{r['over']:.1f} P{r['P']*365.25:.0f}d e{float(r['eccentricity']):.2f} m1 {r['m1']:.2f} m2 {r['m2']:.2f} amp {r['amp']:.3f}+-{r['samp']:.3f} pair{r['amp_pair']:.2f} {r['dark_sig']:.1f}s n{r['n']} chi {r['c0']:.0f}>{r['c']:.0f} {r['solution_type'][7:]}")
