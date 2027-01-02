"""Light of the seven stars, Gaia DR4 (G, BP, RP) and ZTF (g, r, i): own period, then the two dips per orbit, counted from the moment when DESI saw the star racing away."""
import csv,warnings,numpy as np
from sunclock import corr
warnings.filterwarnings('ignore')
S=[('1150','J1150+5218',177.538018,52.316251,59309.22608,300.8,146.4983),('1734','J1734+1347',263.598195,13.799516,59730.42167,1007.7,101.3632),('1041','J1041+5004',160.351320,50.081596,59629.29564,620.1,67.209),('1618','J1618+5604',244.525931,56.079172,59333.39238,222.4,73.3601),('1248','J1248+5408',192.128197,54.134325,59712.18517,933.4,107.3045),('0308','J0308-0054',47.235588,-0.914113,59568.24952,1534.0,133.8909),('1021','J1021+0753',155.311522,7.884927,59689.12155,446.2,68.8546)]
def b(mjd,ra,de):jd=np.asarray(mjd)+2400000.5+69.18/86400;return jd+corr(jd,ra,de)-2457000
def clean(t,f,e):
    f=f/np.median(f);e=e/np.median(f);s=1.48*np.median(abs(f-1));k=abs(f-1)<max(5*s,.25) if s<.08 else abs(f-1)<5*s;return t[k],f[k]/np.median(f[k]),e[k]
def load(n,ra,de):
    o={}
    R=list(csv.DictReader(open(f'd/g/{n}.csv')))
    for c,tk in(('g','g_obs_time'),('bp','bp_obs_time'),('rp','rp_obs_time')):
        q=[(float(r[tk])-1802.5,float(r[c+'_flux']),float(r[c+'_flux_error'])) for r in R if r.get(c+'_flux') and r.get(tk)]
        if len(q)>15:
            t,f,e=np.array(q).T;m=np.median(f);o['Gaia '+c.upper()]=clean(t,f/m,e/m)
    Z=[r for r in csv.DictReader(open(f'd/z/{n}.csv'))]
    for c in 'gri':
        T,F,E=[],[],[]
        for oid in {r['oid'] for r in Z if r['filtercode']=='z'+c}:
            q=[r for r in Z if r['oid']==oid and int(r['catflags'])==0 and np.isfinite(float(r['exptime'] or 'nan')) and np.isfinite(float(r['mjd']))]
            if len(q)<15:continue
            m=np.array([float(r['mag']) for r in q]);f=10**(-.4*(m-np.median(m)));T+=list(b(np.array([float(r['mjd'])+float(r['exptime'])/172800 for r in q]),ra,de));F+=list(f);E+=[float(r['magerr'])*.921 for r in q]
        if len(T)>25:o['ZTF '+c]=clean(np.array(T),np.array(F),np.array(E))
    return o
def harm(t,f,e,P,T,nh=4):
    x=2*np.pi*(t-T)/P;A=np.column_stack([np.ones(len(t))]+[g(k*x) for k in range(1,nh+1) for g in(np.cos,np.sin)]);w=1/np.hypot(e,.003);p,_,_,_=np.linalg.lstsq(A*w[:,None],f*w,rcond=None);r=(f-A@p)*w;c=max(1,(r**2).sum()/(len(t)-A.shape[1]));C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))*c;return p,C,(r**2).sum()
def period(D,P0):
    G=np.linspace(P0*(1-2e-5),P0*(1+2e-5),801);c=np.zeros(len(G))
    for t,f,e in D.values():
        s=1.48*np.median(abs(f-np.median(f)));
        for i,P in enumerate(G):c[i]+=harm(t,f,np.hypot(e,.01),P,3000,2)[2]
    return G[c.argmin()],c.min(),G[c<c.min()+4][[0,-1]] if (c<c.min()+4).any() else (0,0)
def main():
    for n,nm,ra,de,mjd,ex,cyc in S:
        D=load(n,ra,de);P,c,rg=period(D,2*cyc/1440);T=b(mjd+ex/172800,ra,de)
        print('%s period %.7f d (%.7f to %.7f) DESI at BTJD %.5f'%(nm,P,*rg,T))
        # common brightest moment from the egg shape (wave twice per orbit)
        z=sum((lambda p,C:(p[3]-1j*-p[4])/C[3,3])(*harm(t,f,e,P,T)[:2]) for t,f,e in D.values());ph=np.angle(z)/4/np.pi  # brightest at turn ph after DESI (nearest)
        tot=[]
        for k,(t,f,e) in D.items():
            p,C,_=harm(t,f,e,P,T+ph*P);d=-2*p[2];
            # first wave: cos along 'racing', sin along 'quarter of a turn later'
            x=np.arange(4)*np.pi/2;v=[p[0]+sum(p[2*h-1]*np.cos(h*a)+p[2*h]*np.sin(h*a) for h in range(1,5)) for a in x]
            J=np.array([0]+[ (np.cos(h*x[1])-np.cos(h*x[3])) if g==0 else (np.sin(h*x[1])-np.sin(h*x[3])) for h in range(1,5) for g in(0,1)]);s=(J@C@J)**.5;Jm=np.array([0]+[ (np.cos(h*x[0])-np.cos(h*x[2])) if g==0 else 0 for h in range(1,5) for g in(0,1)]);sm=(Jm@C@Jm)**.5
            print('   %-8s %4d points, egg wave %.1f%%, next dip minus other dip %+.1f +- %.1f%%, racing-away peak minus other peak %+.1f +- %.1f%%'%(k,len(t),100*np.hypot(p[3],p[4]),100*(v[1]-v[3]),100*s,100*(v[0]-v[2]),100*sm));tot.append((100*(v[1]-v[3]),100*s,100*(v[0]-v[2]),100*sm,k))
        red=[a for a in tot if a[4] not in('ZTF g','Gaia BP')];w=np.array([1/a[1]**2 for a in red]);m=np.array([a[0] for a in red]);print('   DESI at %.3f turn before the peak; red light together: next dip is %+.2f +- %.2f%%'%(ph,(m*w).sum()/w.sum(),w.sum()**-.5))
if __name__=='__main__':main()
