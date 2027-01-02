"""How steady is the beat of ordinary fast red dwarfs, against the seven stars? One fixed cycle per star, best over all years; then the moment of the wave in each stretch of time."""
import csv,os,warnings,numpy as np
from multiprocessing import Pool
import light
warnings.filterwarnings('ignore')
def wave(t,f,e,P):
    x=2*np.pi*(t-2000)/P;A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x)];w=1/np.hypot(e,.01);g=np.ones(len(t),bool)
    for _ in range(2):
        p=np.linalg.lstsq(A[g]*w[g,None],f[g]*w[g],rcond=None)[0];r=(f-A@p)*w;g=abs(r)<4*max(1,1.48*np.median(abs(r)))
    c=max(1,(r[g]**2).mean());C=np.linalg.inv((A[g]*w[g,None]).T@(A[g]*w[g,None]))*c;return p,C,(np.clip(r,-5,5)**2).sum()
def scan(L,F):
    c=np.zeros(len(F));z=np.zeros(len(F))
    for t,f,e in L:
        w=1/np.hypot(e,.01)**2;y=f-(f*w).sum()/w.sum();v=np.median(y*y*w)*2.2;w=w/max(v,1);y=np.clip(y,-.3,.3)
        for a in range(0,len(F),2000):
            G=2*np.pi*np.outer(F[a:a+2000],t-2000);c[a:a+2000]+=abs(np.exp(-1j*G)@(w*y))**2*2/w.sum()
    return c
def star(a):
    sid,ra,de,c0=a[:4]
    try:
        L=[]
        R=[r for r in csv.DictReader(open(f'd/cg/{sid}.csv' if len(a)<5 else f'd/g/{a[4]}.csv')) if r.get('g_flux')]
        t=np.array([float(r['g_obs_time'])-1802.5 for r in R]);f=np.array([float(r['g_flux']) for r in R]);e=np.array([float(r['g_flux_error']) for r in R]);m=np.median(f);L.append(light.clean(t,f/m,e/m))
        Z=[r for r in csv.DictReader(open(f'd/cz/{sid}.csv' if len(a)<5 else f'd/z/{a[4]}.csv')) if r['filtercode']=='zr' and int(r['catflags'])==0];T,Y,E=[],[],[]
        for o in {r['oid'] for r in Z}:
            q=[r for r in Z if r['oid']==o and np.isfinite(float(r['mjd'])) and np.isfinite(float(r['exptime'] or 'nan'))]
            if len(q)<30:continue
            g=np.array([float(r['mag']) for r in q]);T+=list(light.b(np.array([float(r['mjd'])+float(r['exptime'])/172800 for r in q]),ra,de));Y+=list(10**(-.4*(g-np.median(g))));E+=[float(r['magerr'])*.921 for r in q]
        if len(T)<150 or len(t)<20:return sid,'too little light'
        L.append(light.clean(*map(np.array,(T,Y,E))))
        # is there a real cycle at all? ZTF 2018-2021 alone, no steadiness over the years asked
        f0=1440/c0;T,Y,E=L[1];loc=[]
        for a0,z0 in((1150,1550),(1550,1900),(1900,2250)):
            m=(T>a0)&(T<z0)
            if m.sum()<40:continue
            F=np.arange(f0*.98,f0*1.02,1/400/5);s=scan([(T[m],Y[m],E[m])],F);loc.append((s.max(),F[s.argmax()],m.sum()))
        good=[l for l in loc if l[0]>30]
        if not loc:return sid,'too little light'
        if not good:return sid,'no clear cycle in any single year'
        # first Gaia alone in a wide window, then all together, fine
        f0=1440/c0;F=np.arange(f0*.98,f0*1.02,1/2000/4);s=scan(L[:1],F)+0;k=np.argsort(-s)[:1];F1=np.concatenate([np.arange(F[i]-.0015,F[i]+.0015,1/4000/10) for i in k]);s1=scan(L,F1);fb=F1[s1.argmax()];P=1/fb
        t,f,e=L[1];g,h,u=L[0];ph,er,am=[],[],[]
        for lab,(T,Y,E),B in(('G',L[0],((-200,500),(500,1100),(1100,1860))),('Z',L[1],((1150,1750),(1750,2150),(2150,2500),(2500,2900),(2900,3400),(3400,4100)))):
            for a0,z0 in B:
                m=(T>a0)&(T<z0)
                if m.sum()<18:continue
                p,C,_=wave(T[m],Y[m],E[m],P);A=np.hypot(*p[1:]);am.append(A);ph.append(np.arctan2(p[2],p[1])/2/np.pi);er.append(C[1,1]**.5/A/2/np.pi)
        ph,er,am=map(np.array,(ph,er,am));
        z=np.exp(2j*np.pi*ph);w=1/np.hypot(er,.01)**2;mid=np.angle((z*w).sum());d=np.angle(z*np.exp(-1j*mid))/2/np.pi;ok=er<.08
        if ok.sum()<4:return sid,'cycle seen in single years, but not kept over all years'
        return sid,(P*1440,ok.sum(),np.sqrt(np.average(d[ok]**2,weights=w[ok])),abs(d[ok]).max(),np.median(er[ok]),100*np.median(am[ok]),am[ok].max()/am[ok].min(),s1.max())
    except FileNotFoundError:return sid,'light not fetched'
    except Exception as x:return sid,str(x)[:60]
if __name__=='__main__':
    C=[(r['source_id'],float(r['ra']),float(r['dec']),float(r['cycle_min'])) for r in csv.DictReader(open('control.csv'))]
    K=[(nm,ra,de,cyc,n) for n,nm,ra,de,mjd,ex,cyc in light.S]
    with Pool(8) as p:A=p.map(star,K,chunksize=1);Q=p.map(star,C,chunksize=1)
    def show(r):print('%-20s cycle %.4f min, %d stretches, wander %.3f of a cycle (largest %.3f, own error %.3f), wave %.1f%%, strongest/weakest %.1f, strength %.0f'%(r[0],*r[1]))
    for r in A:show(r) if r[1] and not isinstance(r[1],str) else print(*r)
    G=[r for r in Q if r[1] and not isinstance(r[1],str)];from collections import Counter;print('comparison stars:',len(Q),'| with a wave that can be followed over all years:',len(G),'| others:',dict(Counter(str(r[1]) for r in Q if r[1] is None or isinstance(r[1],str))))
    for r in sorted(G,key=lambda r:r[1][2]):show(r)
    G=[r for r in G if r[1][5]>=2.5];print('comparison stars with a wave of at least 2.5%%: %d'%len(G));w=np.array([r[1][2] for r in G]);a=np.array([r[1][6] for r in G]);lim=dict((r[0],r[1]) for r in A if r[1] and not isinstance(r[1],str))
    for n in('J1150+5218','J1734+1347'):
        if n in lim:print(n,'wander %.3f: comparison stars as steady: %d of %d; as steady and with a wave as constant (strongest/weakest %.1f): %d'%(lim[n][2],(w<=lim[n][2]).sum(),len(w),lim[n][6],((w<=lim[n][2])&(a<=lim[n][6])).sum()))
