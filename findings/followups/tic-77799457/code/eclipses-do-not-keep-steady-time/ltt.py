"""Third star: eclipse times = straight line + circular swing. Data: single TESS times (sun-corrected), and the Gaia light points themselves"""
import io,contextlib,numpy as np,phot as F
with contextlib.redirect_stdout(io.StringIO()): import drift as G
from scipy.optimize import least_squares
from multiprocessing import Pool
n,k,t,e=G.n,G.k,G.t,np.hypot(G.e,.3/1440); p=np.load('d/phot.npy')[0,1:].copy(); d=F.D[4]; TM=3077.; P=7.699712
ph=(d[1]-3077.2177+P/4)%P-P/4; g=(np.abs(ph)<.14)|(np.abs(ph-4.6995)<.16); tg,yg=d[1][g],d[2][g]
def model(q,Po,kind):
    if kind=='line': return lambda x:0*x
    if kind=='bend': return lambda x:q[4]*((x-TM)/1000)**2
    return lambda x:q[4]*np.cos(2*np.pi*(x-TM)/Po)+q[5]*np.sin(2*np.pi*(x-TM)/Po)
def res(q,Po,kind,gaia=True):
    # q: TA (min), gap (min), dP (min per 1000 cycles), JG, a, b (min)
    f=model(q,Po,kind); A=3077.2177+q[0]/1440; Q=P+q[2]/1440/1000; T=A+n*Q+np.where(k,4.6994+q[1]/1440,0); o=[(t-T-f(T)/1440)/e]
    if gaia:
        pp=p.copy(); pp[0]=A; pp[1]=Q; pp[5]=p[5]+(q[1]/1440+4.6994-GAP0)*np.pi/P/1.0; o.append((yg+F.lost(pp,tg-f(tg)/1440,q[3]))/.006); o.append([(q[3]-1)/.5])
    return np.concatenate(o)
x=np.linspace(4.5,4.9,8001); GAP0=x[F.lost(p,p[0]+x,p[9]).argmax()]
def go(a):
    Po,kind,ga=a; best=(9e9,)
    for s in ((0,0),(3,0),(0,3),(-3,0),(0,-3)):
        r=least_squares(res,[0,0,0,p[9],*s],args=(Po,kind,ga),x_scale=[1,1,1,.05,1,1],max_nfev=40)
        if 2*r.cost<best[0]: best=(2*r.cost,r.x)
    return Po,kind,ga,*best
if __name__=='__main__':
    print('gap in the light model %.4f'%GAP0,'Gaia points',len(tg)); per=np.geomspace(300,9000,120); J=[(0,'line',True),(0,'bend',True),(0,'line',False),(0,'bend',False)]+[(x,'swing',g) for g in (True,False) for x in per]
    with Pool(9) as pl: O=pl.map(go,J,chunksize=4)
    for o in O[:4]: print(o[1],'with Gaia' if o[2] else 'TESS only','chi2 %.1f'%o[3],np.round(o[4],2))
    for ga in (True,False):
        s=sorted([o for o in O[4:] if o[2]==ga],key=lambda o:o[3]); print('swing','with Gaia' if ga else 'TESS only','best chi2 %.1f'%s[0][3]); 
        for o in s[:12]: print('   period %.0f d chi2 %.1f size %.1f min'%(o[0],o[3],np.hypot(*o[4][4:])),np.round(o[4],2))
        ok=[o[0] for o in s if o[3]<s[0][3]+4]; print('   periods within 4: ',np.round(sorted(ok)))
    for o in O[:2]: print(o[1],'Gaia misses (sigma)',np.round(res(o[4],1,o[1])[len(n):],1))
    print('coming eclipses: lateness (min) against the steady clock, per model')
    L0=O[0][4]; sw=sorted([o for o in O[4:] if o[2]],key=lambda o:o[3]); pick=[('bend',O[1]),('swing 7.0 yr',sw[0]),('swing 1.6 yr',min([o for o in sw if 560<o[0]<600],key=lambda o:o[3])),('swing 11 yr',min([o for o in sw if 3900<o[0]<4200],key=lambda o:o[3]))]
    import datetime as dt
    A0=3077.2177+L0[0]/1440; Q0=P+L0[2]/1440/1000
    for c in (196,220,243,290,338):
        t0=A0+c*Q0; print(dt.datetime(2014,12,8,12)+dt.timedelta(days=t0),'A steady;',', '.join('%s %+.1f'%(m,(3077.2177+o[4][0]/1440+c*(P+o[4][2]/1440/1000)-t0)*1440+model(o[4],o[0],o[1])(t0)) for m,o in pick))
