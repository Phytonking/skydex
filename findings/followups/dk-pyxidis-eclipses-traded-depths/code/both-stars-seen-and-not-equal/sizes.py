"""DK Pyxidis: 71 TESS eclipses of the entry fitted with two stars of unequal size. A = star hidden in the second eclipse, B = star hidden in the first. Sizes, tilt, ovalness, axis, its turn, clock and light ratio free or held; a parabola runs freely under each eclipse."""
import csv,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from dk import TP,PER,ECC,W0,WD
GX,GW=np.polynomial.legendre.leggauss(40)
def lost(d,r1,r2,u):
    """share of a disc (radius r1, darker at the edge) hidden by a disc of radius r2 at distance d"""
    out=np.zeros(len(d));k=d<r1+r2
    if not k.any():return out
    D=d[k][:,None];lo=np.clip(D-r2,0,r1);lo=np.where(r2>D,0,lo);hi=np.minimum(r1,D+r2);th=(GX+1)/2*np.pi/2;w=GW*np.pi/4;x=lo+(hi-lo)*np.sin(th)**2;jac=(hi-lo)*2*np.sin(th)*np.cos(th)
    c=np.clip((D**2+x**2-r2**2)/(2*D*np.maximum(x,1e-12)),-1,1);I=1-u*(1-np.sqrt(np.clip(1-(x/r1)**2,0,1)));out[k]=(2*x*np.arccos(c)*I*jac*w).sum(1)/(np.pi*r1**2*(1-u/3));return out
def orbit(t,p):
    """p: dTP, dP(1e-5 d), e, w0, wd, cosi, rsum, k=rA/rB, l=B's share of the light"""
    w=p[3]+p[4]*(t-2800)/365.25;n=2*np.pi/(PER+p[1]*1e-5)-p[4]/365.25;M=(n*(t-TP-p[0])+np.pi)%(2*np.pi)-np.pi;e=p[2];E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));s=np.sin(nu+w);return (1-e*np.cos(E))*np.sqrt(np.clip(1-(1-p[5]**2)*s*s,0,1)),s
def mag(t,p,u=.25):
    d,s=orbit(t,p);rB=p[6]/(1+p[7]);rA=p[6]-rB;l=p[8];f=np.ones(len(t));a=s>0;f[a]-=(1-l)*lost(d[a],rA,rB,u);f[~a]-=l*lost(d[~a],rB,rA,u);return -2.5*np.log10(f)
def load():
    r=list(csv.DictReader(open('entry/tess.csv')));t=np.array([float(x['bjd']) for x in r])-2457000;h=np.array([float(x['hours_from_middle']) for x in r]);y=np.array([float(x['dimming_mag']) for x in r]);g=np.cumsum(np.r_[0,(np.diff(t)>.4)|(np.diff(h)<0)]);return t,h,y,g
T,H,Y,GR=load();UG=np.unique(GR);IX=[np.where(GR==u)[0] for u in UG];QQ=[np.linalg.qr(np.c_[1+0*H[i],H[i]/10,(H[i]/10)**2])[0] for i in IX]
FULL=[i for i,ix in enumerate(IX) if len(ix)>45]
def res(p,w=None,u=.25):
    r=Y-mag(T,p,u);o=[]
    for j in FULL:
        i=IX[j];q=r[i];q=q-QQ[j]@(QQ[j].T@q);o.append(q*(1 if w is None else w[j]**.5))
    return np.concatenate(o)/.0015
N0=np.array([0,0,ECC,W0,WD,.2644854,.2999077,1.,.508]);XS=np.array([.01,1,.02,.05,.002,.02,.02,.1,.1]);LO=np.array([-.5,-20,.1,2.5,-.05,.02,.1,.2,.02]);HI=np.array([.5,20,.6,4.,.08,.6,.5,5,.98])
def fit(hold,w=None,u=.25,x0=None):
    """hold: {index: value}"""
    fr=[i for i in range(9) if i not in hold];b=N0.copy() if x0 is None else x0.copy()
    for i,v in hold.items():b[i]=v
    def full(z):x=b.copy();x[fr]=z;return x
    q=least_squares(lambda z:res(full(z),w,u),b[fr],x_scale=XS[fr],bounds=(LO[fr],HI[fr]),max_nfev=40);return full(q.x),2*q.cost
def years(p,ys,u=.25):
    o=[]
    for y in ys:
        t0=(y-2000)*365.25+2451545-2457000;t=t0+np.arange(0,PER,1/144);d,s=orbit(t,p);m=mag(t,p,u);o.append((m[s<0].max(),m[s>0].max()))
    return np.array(o)
def say(p):rB=p[6]/(1+p[7]);J=(1-p[8])/p[8]/p[7]**2;return 'sizes A %.3f B %.3f light B/A %.2f surface A/B %.2f tilt %.1f e %.4f axis(2022.6) %.1f turn %.3f deg/yr'%(p[6]-rB,rB,p[8]/(1-p[8]),J,np.degrees(np.arccos(p[5])),p[2],np.degrees(p[3]),np.degrees(p[4]))
def ends(p):
    ys=np.arange(1940,2321,4.);d=years(p,ys);g=lambda m:m;v=[y for y,x in zip(ys,d) if x[1]<.002];b=[y for y,x in zip(ys,d) if x[0]<.002];e=[y for y,a,c in zip(ys[1:],d[:-1],d[1:]) if (a[0]-a[1])*(c[0]-c[1])<0];return 'second eclipse gone %s, first eclipse gone %s, equal near %s'%((v[0],v[-1]) if v else '-',(b[0],b[-1]) if b else '-',e)
if __name__=='__main__':
    print('eclipses',len(FULL),'points',sum(len(IX[i]) for i in FULL))
    def job(k):
        o=[]
        for hold in({7:k},):p,c=fit(hold);o.append((k,c,p,years(p,[1991.2,2005.4,2019.1,2026.9])))
        return o[0]
    with Pool(3) as q:R=q.map(job,[.45,.5,.55,.6,.65,.7,.8,.9,1.,1.15,1.3,1.6,2.],1)
    for k,c,p,d in R:print('size ratio A/B %.2f misfit %.1f | %s | 1991 %.3f %.3f  2005 %.3f %.3f  2019 %.3f %.3f  2026.9 %.3f %.3f | %s'%(k,c,say(p),*d.ravel(),ends(p)),flush=True)
