import sys,json; sys.path[:0]=['lib','wgh','hvy']; import numpy as np,math,orbit as O; from f import rows,R,mas; from l2 import gap
from concurrent.futures import ProcessPoolExecutor as X
def acc(d,g,order,gt,sel):
    B=O.base(d,order); 
    if gt: B=np.hstack([B,np.sign(g)[:,None],(np.exp(-np.abs(g)/100)*np.sign(g))[:,None]][:1+gt])
    B=B[sel]; y=d['y'][sel]; f=.1; 
    for _ in range(25):
        w=1/np.hypot(d['s'][sel],f)
        for _ in range(3): c,_x=O.lsq(B,y,w); r=y-B@c; w2=w/np.maximum(1,np.abs(r)*w/3)**.5; c,_x=O.lsq(B,y,w2); r=y-B@c
        if np.sum(np.minimum((r*w)**2,9))/(len(y)-B.shape[1])<1.05: break
        f*=1.2
    return 2*c[5:7]
def one(o):
    r=R[(o['a'],o['b'])]; dd=[]; 
    for i in(o['a'],o['b']):
        d=O.reduce_epochs(rows(i)); g,u,sep=gap(r,d); dd.append((d,g))
    out=[]; rng=np.random.default_rng(1); k4=4*math.pi**2
    def val(order,gt,bs):
        A=[]
        for j,(d,g) in enumerate(dd):
            n=len(g); sel=rng.integers(0,n,n) if bs else np.arange(n); A.append(acc(d,g,order,gt,sel)@u*(1 if j==0 else -1))
        a,b=A; K=sep**2/o['p']**3/k4; return a/(a+b),b*K,a*K   # share, min mass bright, min mass faint
    for order,gt in((2,0),(2,1),(2,2),(3,0),(3,2)):
        v=val(order,gt,False)
        try: bs=np.array([val(order,gt,True) for _ in range(60)]); e=(np.percentile(bs,84,0)-np.percentile(bs,16,0))/2
        except Exception: e=[9]*3
        out.append((order,gt,*map(float,v),*map(float,e)))
    return o['a'],out
if __name__=='__main__':
    D=json.load(open('hvy/f.json')); S=D['S']; s={o['a'] for o in S}; import random; random.seed(5); K=random.sample([o for o in D['Q'] if 'fo' in o and o['a'] not in s and o['efo']<.03 and o['rm']<1.5],12)
    with X() as x: Z=list(x.map(one,S+K))
    for o,(i,z) in zip(S+K,Z):
        print('*' if o['a'] in s else ' ',i,f"{1000/o['p']:.0f}pc exp share {o['x']:.3f} exp masses {mas(o['Ma']):.2f} {mas(o['Mb']):.2f}")
        for q in z: print(f"     order {q[0]} gap terms {q[1]}: share {q[2]:.3f}+-{q[5]:.3f} min bright {q[3]:.2f}+-{q[6]:.2f} faint {q[4]:.2f}+-{q[7]:.2f}")
