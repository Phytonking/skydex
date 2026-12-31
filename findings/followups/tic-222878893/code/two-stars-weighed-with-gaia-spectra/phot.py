"""TIC 222878893: sizes, tilt and orbit shape from eclipses in TESS (own light curves), Gaia G, ZTF g and r, ASAS-SN (the last two from the entry's tables). Two stars with darker edges; surface ratio free in each colour."""
import csv,numpy as np,lc as L
from scipy.optimize import least_squares
from multiprocessing import Pool
Q=L.S['b']; mad=L.mad; NM=['tA','P','r1','r2','cosi','ecosw','esinw','F0','JT','JG','Jg','Jr']; U=.5; TM=2773.5
z=np.load('d/lc_b.npz'); k=L.window(Q,z['t'],1.6); D=[]
for s in (54,80): j=k&(z['s']==s); D.append(('T%d'%s,z['t'][j],z['y'][j],np.full(j.sum(),z['e'][j][0]),8))
v=np.array([(float(r['g_obs_time'])-1802.5,float(r['g_flux'])) for r in csv.DictReader(open(f"d/EPOCH_PHOTOMETRY_{Q['gid']}.csv")) if r['g_flux'] not in('','NaN','null')]).T; v=v[:,np.isfinite(v[1])]; v[1]/=np.median(v[1]); D.append(('Gaia',v[0],v[1]-1,np.full(len(v[0]),max(mad(v[1]),.003)),9))
Z=[r for r in csv.DictReader(open('entry/222878893/ztf.csv')) if float(r['chi'])<3]
for b,j in (('zg',10),('zr',11)): w=np.array([(float(r['hjd'])-2457000,10**(-.4*float(r['dm']))) for r in Z if r['filtercode']==b]).T; D.append((b,w[0],w[1]/np.median(w[1])-1,np.full(len(w[0]),mad(w[1])),j))
w=np.array([(float(r['t'])-1802.5,float(r['flux'])) for r in csv.DictReader(open('entry/222878893/ground.csv'))]).T; D.append(('ASAS-SN',w[0],w[1]/np.median(w[1])-1,np.full(len(w[0]),mad(w[1])),10))
def overlap(d,a,b):
    d=np.maximum(d,1e-9); lo=min(a,b); o=np.where(d<=abs(a-b),np.pi*lo**2,0.); k=(d<a+b)&(d>abs(a-b)); x=d[k]; p=np.arccos(np.clip((x*x+a*a-b*b)/(2*x*a),-1,1)); q=np.arccos(np.clip((x*x+b*b-a*a)/(2*x*b),-1,1)); o[k]=a*a*p+b*b*q-.5*np.sqrt(np.maximum((-x+a+b)*(x+a-b)*(x-a+b)*(x+a+b),0)); return o
RR=np.linspace(0,1,15)
def hidden(d,a,b):
    o=np.zeros(len(d)); pr=np.zeros(len(d)); tot=0
    for lo,hi in zip(RR[:-1],RR[1:]): i=1-U*(1-np.sqrt(1-((lo+hi)/2)**2)); c=overlap(d,a*hi,b); o+=i*(c-pr); pr=c; tot+=i*np.pi*a*a*(hi*hi-lo*lo)
    return o/tot
def geom(p,t):
    e=np.hypot(p[5],p[6]); w=np.arctan2(p[6],p[5]); nu=np.pi/2-w; Ea=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2)); M=Ea-e*np.sin(Ea)+2*np.pi*(t-p[0])/p[1]; M=(M+np.pi)%(2*np.pi)-np.pi; A=M+e*np.sin(M)
    for _ in range(9): A=A-(A-e*np.sin(A)-M)/(1-e*np.cos(A))
    v=2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2)); s=np.sin(v+w); return (1-e*np.cos(A))*np.sqrt(np.maximum(1-s*s*(1-p[4]**2),0)),s,np.cos(v+w)+e*np.cos(w)
def lost(p,t,J):
    """star 1 is hidden at tA (s>0)"""
    d,s,_=geom(p,t); o=np.zeros(len(t)); k=d<p[2]+p[3]; l1=p[2]**2/(p[2]**2+J*p[3]**2); a=k&(s>0); b=k&(s<=0); o[a]=l1*hidden(d[a],p[2],p[3]); o[b]=(1-l1)*hidden(d[b],p[3],p[2]); return o
FA=[1.,1.,1.,1.,1.,1.]
def res(p):
    o=[]
    for i,(n,t,y,e,j) in enumerate(D):
        m=-lost(p,t,p[j])*(p[7] if n[0]=='T' else 1); r=y-m; w=1/(1+(r/e/3)**2); r=r-(r*w).sum()/w.sum(); o.append(r/e*FA[i])
    return np.concatenate(o)
X0=np.array([2773.500,33.2779,.025,.025,.01,.0,.2,2400.,1,1,1,1]); XS=np.array([.003,2e-4,.002,.002,.003,.005,.03,60,.05,.05,.05,.05]); LO=np.array([2773,33.2,.005,.005,0,-.9,-.9,1000,.05,.05,.05,.05]); HI=np.array([2774,33.35,.09,.09,.09,.9,.9,6000,9,9,9,9])
def fit(p,idx=None,n=120):
    f=(lambda q:res(q)) if idx is None else (lambda q:res(q)[idx])
    try: s=least_squares(f,np.clip(p,LO+1e-7,HI-1e-7),bounds=(LO,HI),x_scale=XS,loss='cauchy',f_scale=3,max_nfev=n); return 2*s.cost,s.x
    except Exception: return 9e9,p
def st(s): r=np.random.default_rng(s); p=X0.copy(); p[2:4]=r.uniform(.012,.045,2); p[4]=r.uniform(0,.03); p[5]=r.uniform(.2,.4); p[6]=r.uniform(-.1,.5); p[7]=r.uniform(1700,2800); p[8:]=r.uniform(.4,1.8); return fit(p)
def show(p): e=np.hypot(p[5],p[6]); return 'e %.4f w %.1f r1+r2 %.5f r2/r1 %.3f incl %.2f light2/light1 T %.3f G %.3f g %.3f r %.3f'%(e,np.degrees(np.arctan2(p[6],p[5])),p[2]+p[3],p[3]/p[2],np.degrees(np.arccos(p[4])),*(p[8:]*(p[3]/p[2])**2))
if __name__=='__main__':
    print([(d[0],len(d[1]),round(float(d[3][0]),4)) for d in D])
    with Pool(9) as pl: R=sorted(pl.map(st,range(72),chunksize=1),key=lambda v:v[0])
    seen=[]
    for c,p in R:
        if any(abs(c-x)<.5 for x in seen): continue
        seen.append(c); print('%.1f'%c,show(p),'|',' '.join('%s=%.6g'%v for v in zip(NM,p)))
        if len(seen)==7: break
    p=R[0][1]; np.save('d/phot.npy',np.array([np.r_[c,q] for c,q in R if c<R[0][0]+30])); r=res(p); i=0
    for d in D: q=r[i:i+len(d[1])]; i+=len(d[1]); m=lost(p,d[1],p[d[4]])>.01; print('  ',d[0],'in eclipse %d, rms/err there %.2f, outside %.2f'%(m.sum(),np.sqrt(np.median(q[m]**2)*2.2) if m.any() else 0,np.sqrt(np.median(q[~m]**2)*2.2)))
