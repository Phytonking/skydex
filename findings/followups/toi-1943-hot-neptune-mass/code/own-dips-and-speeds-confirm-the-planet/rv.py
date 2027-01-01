"""HARPS: own speeds and the entry's, at the TESS period: swing, colours, halves, stretched orbit, twice the period, shuffles, line shape, calcium"""
import csv,sys,numpy as np
from scipy.stats import spearmanr
R=[r for r in csv.DictReader(open('entry/spectra.csv')) if r['usable']=='1']; O=list(csv.DictReader(open('own.csv'))); o=lambda k:np.array([float(r[k]) for r in O]); t=np.array([float(r['bjd_tdb'])-2457000 for r in R]); pub=np.array([float(r['velocity_km_s']) for r in R])*1e3; ep=np.array([float(r['error']) for r in R])*1e3; ll=np.array([float(r['line_list_velocity_km_s']) for r in R])*1e3; el=np.array([float(r['line_list_error']) for r in R])*1e3; bis=np.array([float(r['bisector']) for r in R])*1e3; wid=np.array([float(r['line_width']) for r in R])*1e3
T0,P=3091.697304,1.7425730; J=np.geomspace(.3,40,45)
def fit(y,e,X,t=t):
    W=1/(e**2+J[:,None]**2); b=None
    A=np.einsum('jn,na,nb->jab',W,X,X); B=np.einsum('jn,na,n->ja',W,X,y); z=np.linalg.solve(A,B[...,None])[...,0]; r=y-z@X.T; L=-.5*(r*r*W).sum(1)+.5*np.log(W).sum(1); i=L.argmax(); return L[i],J[i],z[i],np.sqrt(np.diag(np.linalg.inv(A[i])))
sn=lambda P,t=t:-np.sin(2*np.pi*(t-T0)/P); cs=lambda P,t=t:np.cos(2*np.pi*(t-T0)/P); one=np.ones(len(t))
if __name__=='__main__':
    run=(t>2700).astype(float)
    for n,y,e in (('entry speeds',pub,ep),('entry line list',ll-np.median(ll),el),('own, all',o('v'),o('e')),('own, blue',o('blue'),o('eb')),('own, middle',o('mid'),o('em')),('own, red',o('red'),o('er'))):
        L0=fit(y,e,one[:,None]); a=fit(y,e,np.c_[one,sn(P)]); b=fit(y,e,np.c_[one,sn(P),cs(P)]); c=fit(y,e,np.c_[1-run,run,sn(P)]); d=fit(y,e,np.c_[one,sn(2*P)]); d2=fit(y,e,np.c_[one,sn(2*P),cs(2*P)])
        print('%-16s K %.1f +- %.1f, extra %.1f, gain %.1f | free phase: K %.1f, off by %.2f +- %.2f d, gain %.1f | level per season K %.1f +- %.1f (step %.1f +- %.1f) | 3.49 d: K %.1f gain %.1f, free phase gain %.1f'%(n,a[2][1],a[3][1],a[1],a[0]-L0[0],np.hypot(*b[2][1:]),np.arctan2(-b[2][2],b[2][1])*P/2/np.pi,b[3][2]/np.hypot(*b[2][1:])*P/2/np.pi,b[0]-L0[0],c[2][2],c[3][2],c[2][1]-c[2][0],np.hypot(c[3][0],c[3][1]),d[2][1],d[0]-L0[0],d2[0]-L0[0]))
    y,e=o('v'),o('e'); L0=fit(y,e,one[:,None])[0]; g=fit(y,e,np.c_[one,sn(P)])[0]-L0; r=np.random.default_rng(1); h=np.array([(lambda q:fit(y[q],e[q],np.c_[one,sn(P)])[0]-fit(y[q],e[q],one[:,None])[0])(r.permutation(len(y))) for _ in range(4000)]); print('speeds shuffled over the dates: gain >= %.1f in %d of 4000, best %.1f'%(g,(h>=g).sum(),h.max()))
    f=np.arange(1/60,.98,1/3000); A=np.array([fit(y,e,np.c_[one,sn(1/x),cs(1/x)])[0]-L0 for x in f]); s=[]
    for i in np.argsort(A)[::-1]:
        if all(abs(f[i]-x)>.004 for x,_ in s): s.append((f[i],A[i]))
        if len(s)==6: break
    print('no period given:',' '.join('%.3f d (+%.1f)'%(1/x,a) for x,a in s))
    for n,k in (('season 1 only',t<2700),('season 2 only',t>2700),('first half',np.arange(len(t))<15),('second half',np.arange(len(t))>=15),('even cycles',np.round((t-T0)/P)%2==0),('odd cycles',np.round((t-T0)/P)%2==1)):
        if k.sum()>5: z=fit(y[k],e[k],np.c_[one,sn(P)][k]); print('  %s: %d spectra, K %.1f +- %.1f'%(n,k.sum(),z[2][1],z[3][1]))
    from scipy.optimize import minimize
    def ecc(p,y,e):
        h,k=p; ec=np.hypot(h,k)
        if ec>.8: return 1e9,0
        w=np.arctan2(k,h); nu=np.pi/2-w; E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2)); M=2*np.pi*(t-T0)/P+E-ec*np.sin(E); E=M.copy()
        for _ in range(30): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
        v=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2)); z=fit(y,e,np.c_[one,np.cos(v+w)+ec*np.cos(w)]); return z[0],z[2][1]
    gr=np.linspace(-.6,.6,61); Q=np.array([[ecc((a,b),y,e)[0] if np.hypot(a,b)<.62 else -1e9 for a in gr] for b in gr]); pr=np.exp(Q-Q.max())/np.maximum(np.hypot(*np.meshgrid(gr,gr)),.02); ec=np.hypot(*np.meshgrid(gr,gr)).ravel(); q=np.argsort(ec); cu=np.cumsum(pr.ravel()[q])/pr.sum(); i=np.unravel_index(Q.argmax(),Q.shape); print('stretched orbit: best e %.2f, gain %.1f over round; e below %.2f (95%%)'%(np.hypot(gr[i[0]],gr[i[1]]),Q.max()-fit(y,e,np.c_[one,sn(P)])[0],ec[q][np.searchsorted(cu,.95)]))
    C=list(csv.DictReader(open('ca.csv'))); Ca=np.array([float(x['S']) for x in C]); Ha=np.array([float(x['Ha']) for x in C]); res=y-np.c_[one,sn(P)]@fit(y,e,np.c_[one,sn(P)])[2]
    for n,x in (('calcium',Ca),('H alpha',Ha),('line lean',bis),('line width',wid)):
        u=(x-np.median(x))/x.std()*5; E=np.full(len(y),.5); g0=fit(u,E,one[:,None])[0]; B=np.array([fit(u,E,np.c_[one,sn(1/q),cs(1/q)])[0]-g0 for q in f]); gp=fit(u,E,np.c_[one,sn(P),cs(P)])[0]-g0; a,b=spearmanr(x,y),spearmanr(x,res); print('%-10s median %.4f scatter %.4f | with speed r %.2f p %.2f, planet out r %.2f p %.2f | gain at 1.74 d %.1f, at 3.49 d %.1f, best %.1f at %.2f d'%(n,np.median(x),x.std(),a[0],a[1],b[0],b[1],gp,fit(u,E,np.c_[one,sn(2*P),cs(2*P)])[0]-g0,B.max(),1/f[B.argmax()]))
    w=csv.writer(open('p_rv.csv','w'),lineterminator='\n'); w.writerow(['phase','speed','err']); m=fit(y,e,np.c_[one,sn(P)])[2][0]
    for a,b,c in sorted(zip(((t-T0)/P+.5)%1-.5,y-m,e)): w.writerow(['%.4f'%a,'%.2f'%b,'%.2f'%c])
