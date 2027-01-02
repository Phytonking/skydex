import csv,json,sys,math,numpy as np; sys.path.insert(0,'lib'); csv.field_size_limit(10**9); import orbit as O
from scipy.optimize import least_squares
def load(i,blend):
    R=list(csv.DictReader(open(f'img/ep/{i}_EPOCH_ASTROMETRY.csv')))
    for r in R:
        r['was']=r['blended']; 
        if blend: r['blended']='false'
    d=O.reduce_epochs(R); return d,(float(R[0]['ra0']),float(R[0]['dec0']))
A,ra=load('5848753805085988352',False); B,rb=load('5848753805093944704',False); Bx,_=load('5848753805093944704',True); Ax,_=load('5848753805085988352',True)
print(len(A['t']),len(Ax['t']),len(B['t']),len(Bx['t'])); off=np.array([(rb[0]-ra[0])*math.cos(math.radians(ra[1]))*3.6e6,(rb[1]-ra[1])*3.6e6]); print('ref offset',off)
# position of each epoch of B relative to the acceleration model of A, along the scan
H=json.load(open('img/d.json')); hst=np.array([np.mean([h[k] for h in H[:1]+H[1:4]]) for k in('dE','dN')]); th=H[0]['t']-2017.5; print('HST',hst,th)
w=1/np.hypot(A['s'],.3); M=O.base(A,3); c,_=O.lsq(M,A['y'],w)
print('B epochs: t, psi, along-scan gap, residual from linear relative motion')
cA=c
def rel(d): MA=O.base(d,3); return d['y']-MA@cA+np.sin(d['psi'])*off[0]+np.cos(d['psi'])*off[1]   # B-A along scan
for nm,d in(('clean',B),('all',Bx)):
    y=rel(d); S,C,t=np.sin(d['psi']),np.cos(d['psi']),d['t']
    X=np.array([S,C,S*t,C*t,S*t*t,C*t*t]).T; XX=np.vstack([X,[[1,0,th,0,th*th,0],[0,1,0,th,0,th*th]]]); YY=np.r_[y,hst]; W=1/np.r_[np.hypot(d['s'],1.5),4,4]
    r=least_squares(lambda q:(YY-XX@q)*W,np.r_[348,-215,14,25,-15,5],loss='soft_l1',x_scale=[10,10,5,5,3,3]); q=r.x; cov=np.linalg.inv(r.jac.T@r.jac); rs=YY-XX@q
    print(nm,'rel pos,vel,half acc',q.round(1),'+-',np.sqrt(np.diag(cov)).round(1),'rms',np.sqrt(np.mean(rs[:-2]**2)).round(2),'median',np.median(abs(rs[:-2])).round(2),'hst',rs[-2:].round(1))
    if nm=='all':
        for a,b,e,f in zip(t,y,d['psi'],rs): print(f'   {a:.2f} psi {math.degrees(e)%360:.0f} gap {b:.1f} res {f:.1f}')
