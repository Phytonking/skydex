"""Random orbits again with TESS weighed down and with ZTF alone; second eclipse in two halves of the ZTF data; chart; forecasts."""
import numpy as np,re
from multiprocessing import Pool
from rival import *
from delay import BN,SE
from astropy.time import Time
TN=np.isin(U,np.unique(NN[BN>=3]));CC={'TESS weighed down':C*np.where(TN,.25,1.)[:,None],'ZTF alone':C*(~TN)[:,None]}
def rnd(a):
    nm,J=a;Po,e,f,w=J;Cx=CC[nm];X,Y=kepl(2*np.pi*(T-f*Po)/Po,e);return free([X*np.sin(w)+Y*np.cos(w)],Cx).fun
if __name__=='__main__':
    rg=np.random.default_rng(9);J=[(np.exp(rg.uniform(np.log(150),np.log(3000))),rg.uniform(0,.85),rg.uniform(),rg.uniform(0,2*np.pi)) for _ in range(1800)];B=np.load('red.npy')
    with Pool(9) as p:
        for nm in CC:
            n0=free([],CC[nm]).fun;g0=n0-free([delay(T)],CC[nm]).fun;R=n0-np.array(p.map(rnd,[(nm,j) for j in J],20));k=np.argsort(-R)[:5];print(nm,'Gaia orbit gains %.1f; random orbits as good: %d of %d; best'%(g0,(R>=g0).sum(),len(R)),' '.join('%.0f d %.1f;'%(J[i][0],R[i]) for i in k))
    q=[1056.,.81,2897.,0,-2.4,2.3,9.2,0]
    def cur(t,q,w):X,Y=kepl(2*np.pi*(t-q[2])/q[0],q[1]);return q[4]+q[5]*(t-2800)/1000+q[6]*(X*np.sin(w)+Y*np.cos(w))
    wb=np.radians(168.)+np.pi;yr=lambda t:2014.5+(t+2457000-2456839)/365.25
    with open('c_line.csv','w') as f:
        f.write('year,minutes\n');[f.write('%.3f,%.3f\n'%(yr(t),cur(t,q,wb))) for t in np.linspace(1700,4000,200)]
    with open('c_ztf.csv','w') as f,open('c_tess.csv','w') as h:
        f.write('year,minutes\n');h.write('year,minutes\n')
        for l in open('steps.txt'):
            m=re.match(r'\((\d+), (\d+)\) +late ([-+.\d]+) \+- ([.\d]+)',l)
            if m and float(m[4])<3:f.write('%.3f,%s\n'%(yr((int(m[1])+int(m[2]))/2),m[3]))
            m=re.match(r'TESS (\d+) +late ([-+.\d]+)',l)
            if m:h.write('%.3f,%s\n'%(yr({56:2839,83:3572}[int(m[1])]),m[2]))
    d0=delay(TT)
    sh=np.exp(-(abs(DT*1440+2.15*d0+2.03-2.6*(TT-2800)/1000)/np.exp(X0[2]))**np.exp(X0[3]))
    for b,nm in((0,'g'),(1,'r'),(2,'i')):
        for s in(False,True):
            o=[]
            for k in(TT<2600,TT>=2600):
                j=(BN==b)&(SE==s)&k;A=np.c_[np.ones(j.sum()),-sh[j]];w=1/SG[j]
                for _ in range(5):z=np.linalg.lstsq(A*w[:,None],FF[j]*w,rcond=None)[0];r=(FF[j]-A@z)/SG[j];w=1/SG[j]/np.sqrt(1+(r/3)**2)
                o.append('%.1f +- %.1f%% (%d points inside)'%(100*z[1],100*max(1,r.std())*np.linalg.inv((A/SG[j][:,None]).T@(A/SG[j][:,None]))[1,1]**.5,(sh[j]>.3).sum()))
            print('light lost,',nm,('main','second')[s],'before / after July 2021:',' / '.join(o))
    days=['2026-09-01','2026-12-01','2027-07-01','2027-10-01','2027-12-01','2028-03-01','2028-08-01'];t=Time(days).jd-2457000
    F=np.array([cur(t,[x[1],x[2],x[3],0,x[5],x[6],x[7]],np.radians(x[11])+np.pi) for x in B]);print('forecast, minutes late:',' | '.join('%s %+.0f +- %.0f'%(a,b_,c_) for a,b_,c_ in zip(days,cur(t,q,wb),F.std(0))))
    print('mean period %.7f d, middle %.5f'%(P+2.3/1440/1000*P,T0+(-2.4-2.3*.5)/1440))
