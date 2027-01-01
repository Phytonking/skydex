"""Checks of the third-star orbit. python checks.py draws|plant|rest"""
import sys,pickle,csv,numpy as np
import orbit as O
from orbit import *
ALL=('ZTF g','ZTF r','Gaia G')
def curve(p,Po,t): e=.95/(1+np.exp(-p[0])); a,b=delay(t,Po,e,p[1]*Po); return np.c_[a,b,np.ones(len(t)),(t-2600)/1000]@p[2:6]
def lightchi(ocf,names,sh=.15):
    """chi2 of the eclipse light with the clock given; only the depths are free; one point counts 16 at most"""
    o=0
    for n in names:
        d=least_squares(lambda d:lres(n,ocf(LG[n][0])+sh*LG[n][3],d),[.4,.055] if n!='Gaia G' else [.37,.08],loss='soft_l1',f_scale=3.).x; o+=np.minimum(lres(n,ocf(LG[n][0])+sh*LG[n][3],d)**2,16).sum()
    return o
def draw(r):
    """light delay of one draw of the entry; offset, slope and the shift between the two eclipses are set by the TESS times"""
    MA,MB,MC,Po,e,i,w,tp=[float(r[k]) for k in('M_A','M_B','M_C','P_out','e_out','i_out','omega_out','T_peri')]; a=((MA+MB+MC)*(Po/365.25)**2)**(1/3)*MC/(MA+MB+MC)*np.sin(np.radians(i))*499.0048/60; w=np.radians(w); b=None
    for s in(1,-1):
        f=lambda t:(lambda q:s*a*(q[0]*np.cos(w)+q[1]*np.sin(w)))(delay(t,Po,e,tp)); A=np.c_[np.ones(len(tt)),(tt-2600)/1000,od]/er[:,None]; z=np.linalg.lstsq(A,(oc-f(tt))/er,rcond=None)[0]; x=(((oc-f(tt))/er-A@z)**2).sum()
        if b is None or x<b[0]: b=(x,lambda t,f=f,z=z:f(t)+z[0]+z[1]*(t-2600)/1000,z[2])
    return Po,e,b[0],lightchi(b[1],ALL[:2],b[2]),lightchi(b[1],ALL[2:],b[2]),b[1](np.array([1230.]))[0],b[1](np.array([3900.]))[0],b[1](np.array([4591.74]))[0]
def sim(a):
    """light made up with a true period, same dates and noise; then the same fit"""
    Pt,seed,p=a; g=np.random.default_rng(seed); oc0,LG0=O.oc.copy(),dict(O.LG); L={}
    O.oc=curve(p,Pt,tt)+p[6]*od+g.normal(0,.25,len(tt))
    for i,n in enumerate(ALL): t,f,s,q,x=LG0[n]; y=x-(curve(p,Pt,t)+p[6]*q)/1440; d=p[7+2*i:9+2*i]; O.LG[n]=(t,1-np.where(q==0,d[0]*ecl(y,*Q[0]),d[1]*ecl(y,*Q[1]))+g.normal(0,s,len(t)),s,q,x)
    gr=[2100,2250,2400,2550,2800,3150,3600,4050,4800]; c=[O.fit(float(P_),ALL,tps=6)[0] for P_ in gr]; O.oc=oc0; O.LG.update(LG0); return Pt,gr[int(np.argmin(c))],min(c[5:])-min(c[:5])
if __name__=='__main__':
    out=pickle.load(open('d/orbit.pkl','rb')); B=min(out['TESS + ZTF + Gaia light'],key=lambda x:x[1]); w=sys.argv[1]
    if w=='draws':
        rows=[r for f in('draws0.csv',) for r in csv.DictReader(open('entry/'+f))]; g=np.random.default_rng(1); rows=[rows[i] for i in g.choice(len(rows),450,replace=False)]; rows+=[r for r in csv.DictReader(open('entry/draws0.csv')) if float(r['P_out'])>3200][:80]
        with Pool(9) as p: D=np.array(p.map(draw,rows,chunksize=5))
        for lo,hi in((2000,2250),(2250,2350),(2350,2450),(2450,2600),(2600,3000),(3000,5000)):
            k=(D[:,0]>=lo)&(D[:,0]<hi)
            if k.any(): print('entry draws %d-%d d: %3d | own TESS times chi2 %.0f | ZTF %.0f, Gaia light %.0f (medians) | clock in Apr 2018 %.1f min, Aug 2025 %.1f'%(lo,hi,k.sum(),*np.median(D[k,2:5],0),*np.median(D[k,5:7],0)))
        d=D[:450]; c=d[:,3]+d[:,4]+d[:,2]; W=np.exp(-.5*(c-c.min())); W/=W.sum(); o=np.argsort(d[:,0]); q=np.interp([.025,.16,.5,.84,.975],np.cumsum(W[o]),d[o,0]); print('entry draws weighted by all our clock data: %.0f (68%%: %.0f-%.0f, 95%%: %.0f-%.0f) d; %.0f draws count'%(q[2],q[1],q[3],q[0],q[4],1/(W**2).sum()))
    if w=='plant':
        o4=min(out['TESS + ZTF + Gaia light'],key=lambda x:abs(x[0]-4050))
        with Pool(9) as p: r=p.map(sim,[(B[0],s,B[6]) for s in range(9)]+[(4050.,s,o4[6]) for s in range(9)],chunksize=1)
        for Pt in(B[0],4050.): z=[x for x in r if x[0]==Pt]; print('made up with %.0f d: best grid periods %s; long minus short chi2: median %.0f, lowest %.0f, highest %.0f'%(Pt,sorted(x[1] for x in z),np.median([x[2] for x in z]),min(x[2] for x in z),max(x[2] for x in z)))
    if w=='rest':
        Po,c,e,tp,A,om,p=B; print('best: %.0f d, stretch %.2f, closest BTJD %.1f, delay %.2f min, secondary shift %.2f min; TESS scatter %.2f min'%(Po,e,tp,A,p[6],(oc-curve(p,Po,tt)-p[6]*od).std())); aS=A*60/499.0048; fm=aS**3/(Po/365.25)**2; from scipy.optimize import brentq; print('mass function %.4f; third star %.2f Suns (pair 1.24 Suns, seen edge-on)'%(fm,brentq(lambda m:m**3/(1.24+m)**2-fm,.01,5)))
        # no third star: straight and curved clock with all light
        for nm,dg in(('straight clock',1),('curved clock',2)):
            A_=np.c_[[((tt-2600)/1000)**i for i in range(dg+1)]+[od]].T; z=np.linalg.lstsq(A_/er[:,None],oc/er,rcond=None)[0]; f=lambda t:sum(z[i]*((t-2600)/1000)**i for i in range(dg+1)); print(nm,': TESS scatter %.2f min, light chi2 %.0f; third star: %.0f'%((oc-A_@z).std(),lightchi(f,ALL,z[-1]),lightchi(lambda t:curve(p,Po,t),ALL,p[6])))
        # Gaia speeds: how fast the pair moves away is the slope of the delay
        V=[r for r in csv.DictReader(open('entry/velocities.csv'))]; t=np.array([float(r['btjd']) for r in V]); v=np.array([float(r['radial_velocity']) for r in V]); s=np.array([float(r['radial_velocity_error']) for r in V])
        for nm,q in(('best',B),('3000 d',min(out['TESS + ZTF + Gaia light'],key=lambda x:abs(x[0]-3000))),('4050 d',min(out['TESS + ZTF + Gaia light'],key=lambda x:abs(x[0]-4050)))):
            pp=q[6].copy(); pp[5]=0; o=(curve(pp,q[0],t+1)-curve(pp,q[0],t-1))/2/1440*299792.458; ph=2*np.pi*(t-T0-curve(q[6],q[0],t)/1440)/P; X=np.c_[np.ones(len(t)),np.sin(ph),np.cos(ph),o]; 
            sj=np.hypot(s,1.); C=np.linalg.inv((X/sj[:,None]).T@(X/sj[:,None])); z=C@((X/sj[:,None]).T@(v/sj)); r=v-X@z; X0=X[:,:3]; z0=np.linalg.lstsq(X0/sj[:,None],v/sj,rcond=None)[0]; r1=v-o; z1=np.linalg.lstsq(X0/sj[:,None],r1/sj,rcond=None)[0]; print('Gaia speeds,',nm,': size of the outer swing %.2f+-%.2f (1 = as foretold); chi2 without third star %.0f, as foretold %.0f, %d visits'%(z[3],C[3,3]**.5,(((v-X0@z0)/sj)**2).sum(),(((r1-X0@z1)/sj)**2).sum(),len(t)))
        # forecast with every period allowed at 2 sigma
        L=out['TESS + ZTF + Gaia light']; c=np.array([x[1] for x in L]); import datetime as dt
        for n in(1118,1194,1270,1420,1571):
            t=T0+n*P; f=np.array([curve(x[6],x[0],np.array([t]))[0] for x in L]); k=c<c.min()+4; k1=c<c.min()+1; d=(dt.datetime(2014,12,8,12)+dt.timedelta(days=t)).strftime('%Y-%m-%d'); print('primary %d %s: %.1f min from the straight clock (1 sigma %.1f to %.1f; 2 sigma %.1f to %.1f)'%(n,d,f[c.argmin()],f[k1].min(),f[k1].max(),f[k].min(),f[k].max()))
        x=np.arange(-150,5500,25.); w=csv.writer(open('p_fit.csv','w'),lineterminator='\n'); w.writerow(['year','min']); [w.writerow(['%.3f'%yr(a),'%.2f'%b]) for a,b in zip(x,curve(p,Po,x))]
        o=csv.writer(open('profile.csv','w'),lineterminator='\n'); o.writerow('data,period_d,chi2_above_best,stretch,delay_min'.split(',')); [o.writerow([k,'%.0f'%q[0],'%.2f'%(q[1]-min(y[1] for y in v_)),'%.3f'%q[2],'%.2f'%q[4]]) for k,v_ in out.items() for q in v_]
