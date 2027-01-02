# two-star fit of the HST frames: separation, angle and flux ratio of DENIS J1454-6604
import glob,json,math,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares
p=next(x for x in json.load(open('ucb/d.json')) if x['a']['source_id']=='5848753805085988352'); a=p['a']; F=float; out=[]
def mof(q,x,y): x0,y0,A,s,t,e1,e2=q; u,v=x-x0,y-y0; return A*(1+((1+e1)*u*u+(1-e1)*v*v+2*e2*u*v)/s**2)**-t
for f in sorted(glob.glob('img/icp505*_flc.fits')):
    h=fits.open(f); H=h[0].header; w=WCS(h[4].header,h); x0,y0=2053,221; n=17; d=h[4].data[y0-n:y0+n+1,x0-n:x0+n+1].astype(float); er=h[5].data[y0-n:y0+n+1,x0-n:x0+n+1]; dq=h[6].data[y0-n:y0+n+1,x0-n:x0+n+1]
    Y,X=np.mgrid[-n:n+1,-n:n+1]; ok=(dq&~(64+2048+32))==0; m=ok.copy()
    def model(q): return q[9]+mof(q[:7],X,Y)+mof([q[0]+q[7],q[1]+q[8],q[2]*q[10],*q[3:7]],X,Y)
    def res(q): z=(d-model(q))/np.hypot(er,.04*np.clip(model(q),0,None)); return z[m]
    best=None
    for sx,sy in((-4.5,9),(-4,8.5)):
        q0=[0,0,d[n-2:n+3,n-2:n+3].max(),1.6,2.2,0,0,sx,sy,np.median(d),.12]
        for it in range(4):
            r=least_squares(res,q0,loss='soft_l1'); q0=r.x; z=(d-model(q0))/np.hypot(er,.04*np.clip(model(q0),0,None)); m=ok&(abs(z)<6)|((X-q0[0])**2+(Y-q0[1])**2<4)&ok
        if best is None or r.cost<best.cost: best=r
    q=best.x; C=np.linalg.pinv(best.jac.T@best.jac)*max(1,2*best.cost/m.sum()); s=np.sqrt(np.diag(C))
    r1=w.all_pix2world(x0+q[0],y0+q[1],0); r2=w.all_pix2world(x0+q[0]+q[7],y0+q[1]+q[8],0); dE=(r2[0]-r1[0])*math.cos(math.radians(r1[1]))*3.6e6; dN=(r2[1]-r1[1])*3.6e6
    t=2015+(H['EXPSTART']-57023)/365.25; o=dict(f=H['FILTER'],t=t,dE=float(dE),dN=float(dN),err=float(np.hypot(s[7],s[8])*40/1.4),dmag=float(-2.5*math.log10(q[10])),edm=float(1.086*s[10]/q[10]),ra=float(r1[0]),dec=float(r1[1])); out.append(o)
    print(o['f'],f"t={t:.3f} sep {math.hypot(dE,dN):.1f} mas PA {math.degrees(math.atan2(dE,dN))%360:.1f} dE {dE:.1f} dN {dN:.1f} +-{o['err']:.1f} dmag {o['dmag']:.2f}+-{o['edm']:.2f} shape {q[3]:.2f} {q[4]:.2f} chi {2*best.cost/m.sum():.1f}")
json.dump(out,open('img/d.json','w'))
print('DR4 2017.5 dE dN',p['sep']*1e3*math.sin(math.radians(p['pa'])),p['sep']*1e3*math.cos(math.radians(p['pa'])),'rel pm',F(p['f']['pmra'])-F(a['pmra']),F(p['f']['pmdec'])-F(a['pmdec']))
