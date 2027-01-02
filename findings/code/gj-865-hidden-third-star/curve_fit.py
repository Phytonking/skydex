import json,sys,csv,os,math,numpy as np,collections; sys.path.insert(0,'lib'); csv.field_size_limit(10**9); import orbit as O
from concurrent.futures import ProcessPoolExecutor as X
def red(i):
    f=f'wgh/ep/{i}_EPOCH_ASTROMETRY.csv'
    if not os.path.exists(f): return None
    return O.reduce_epochs(list(csv.DictReader(open(f))))
def fit(d,order,y=None):
    X_=O.base(d,order); fl=.3; y=d['y'] if y is None else y
    for _ in range(12):
        W=1/np.hypot(d['s'],fl); c,chi=O.lsq(X_,y,W); r=(y-X_@c)*W; k=np.sum(np.clip(r**2,0,9))/(len(y)-X_.shape[1])
        if k<1.05: break
        fl*=math.sqrt(k)*1.05
    return c,np.linalg.inv((X_*W[:,None]).T@(X_*W[:,None])),fl,float(np.sqrt(np.mean((y-X_@c)**2)))
def one(o):
    r={}
    F=lambda k,q:float(o[k][q]); de=math.radians(F('a','dec')); dx=np.array([(F('f','ra')-F('a','ra'))*math.cos(de)*3.6e6,(F('f','dec')-F('a','dec'))*3.6e6]); pa=math.degrees(math.atan2(*dx))%360; r['pa']=pa
    for k,sgn in(('a',1),('f',-1)):
        d=red(o[k]['source_id'])
        if d is None or len(d['t'])<14: r[k]=None; continue
        c,C,fl,rms=fit(d,2); c1,_,fl1,rms1=fit(d,1); ac=2*c[5:7]; Ca=4*C[5:7,5:7]; A=float(np.hypot(*ac)); u=ac/A; s=float(math.sqrt(u@Ca@u)); v=np.array([-u[1],u[0]]); sp=math.degrees(math.sqrt(v@Ca@v)/A); tgt=(pa if sgn>0 else pa+180)%360; da=(math.degrees(math.atan2(*ac))-tgt+180)%360-180
        plx=float(c[2]); m=A*(np.hypot(*dx))**2/plx**3/39.48*1047.6
        r[k]=dict(n=len(d['t']),acc=A,sig=A/s,da=da,spa=sp,plx=plx,mother=m,em=m*s/A,fl=fl,rms=rms,rms1=rms1,span=float(np.ptp(d['t'])),ac=ac.tolist())
    return r
if __name__=='__main__':
    L=json.load(open('wgh/a.json'))
    with X() as x: R=list(x.map(one,L,chunksize=4))
    for o,r in zip(L,R): o['r']=r
    json.dump(L,open('wgh/c.json','w'))
    for nm,S in(('not ESA',[o for o in L if not o['res']]),('ESA',[o for o in L if o['res']])):
        for k in 'af':
            Q=[o['r'][k] for o in S if o['r'][k]]; D=[q for q in Q if q['sig']>5]; G=[q for q in D if abs(q['da'])<20]; print(nm,k,'n',len(S),'fit',len(Q),'5 sigma',len(D),'aligned <20',len(G),'hist |da|',np.histogram([abs(q['da']) for q in D],[0,10,20,40,90,180])[0])
    for o in sorted([o for o in L if not o['res'] and any(o['r'][k] and o['r'][k]['sig']>5 and abs(o['r'][k]['da'])<30 for k in 'af')],key=lambda o:-o['plx']):
        print(o['a']['source_id'],f"{1000/o['plx']:.0f}pc {o['sep']:.2f}\" {o['au']:.0f}au M{o['MA']:.1f}/{o['MF']:.1f} G{float(o['a']['phot_g_mean_mag']):.1f}",*[f"{k}: acc {q['acc']:.2f} {q['sig']:.0f}s da {q['da']:.0f}+-{q['spa']:.0f} m_other {q['mother']:.0f}+-{q['em']:.0f} fl {q['fl']:.1f} n{q['n']}" if (q:=o['r'][k]) else k+': -' for k in 'af'])
