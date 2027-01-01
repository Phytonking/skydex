"""For every mass of the giant: lightest-possible companion mass from the orbit, how bright a normal star of that mass would be, and whether the two light tests would have seen it."""
import csv,sys,numpy as np
import orb;from orb import *
Bm,Vm=float(sys.argv[1]),float(sys.argv[2]);EBV=.169;G=12.057
S=[l.split() for l in open('d/dw.txt')];i0=next(i for i,l in enumerate(S) if l and l[0]=='#SpT');H=S[i0];c={n:H.index(n) for n in('Mv','B-V','M_G','Msun')};D=[]
for l in S[i0+1:i0+118]:
    try:D.append([float(l[c['Msun']]),float(l[c['Mv']])+float(l[c['B-V']]),float(l[c['M_G']])])
    except Exception:pass
D=np.array([x for x in D if .3<x[0]<2.6]);D=D[np.argsort(D[:,0])]
mag=lambda m,j:np.interp(m,D[:,0],D[:,j])
sky={}
# sky test: light share from the size ratio; Gaia's own zero point 0.048 with an error of 0.010 and 0 as the other case
def sky(M1):
    d=load('t');d['zp']=.048;q=noise(d,fit(d,M1,[Q0])[1],M1);bs=np.arange(.7,1.21,.05);zs=.048+np.arange(-.03,.031,.01);X=[]
    for z in zs:
        d['zp']=z
        for b in bs:x=fit(d,M1,[q],beta=b);X.append([z,b,x[0],x[1][6]])
    d['zp']=.048;x=fit(d,M1,[q]);return M1,np.array(X),x[1][6]
Q0=None
def init(q):
    global Q0;Q0=q
if __name__=='__main__':
    d=load('t');d['zp']=.048;G0=[[np.log(3.),e,T,w,O,ci,2.] for e in(.02,.1) for T in np.arange(0,3,.75) for w in(0,1.57,3.14,4.7) for O in(2.7,5.85) for ci in(-.23,.23)]
    q=min((fit(d,1.91,[q],nf=60) for q in G0[::3]),key=lambda b:b[0])[1]
    L=[r for r in csv.DictReader(open('light.csv')) if r['patterns']=='3'];ms={'A2':1.98,'A6':1.83,'A7':1.77,'F0':1.61,'F5':1.33,'F7':1.21,'G3':.99,'G5':.98};o=np.array(sorted((ms[r['star']],float(r['target']),float(r['giants_sd']),float(r['giants_max'])) for r in L))
    w=csv.writer(open('mass.csv','w'));w.writerow('giant,companion,expected_blue_light,measured,sd,sigma_blue,largest_in_giants,expected_G_light,sky_light,sky_sd,sigma_sky'.split(','))
    with Pool(8,init,(q,)) as p:
        for M1,X,m2 in p.map(sky,[.6,.8,1.,1.2,1.5,1.91,2.2,2.6]):
            pri=-.5*((X[:,0]-.048)/.01)**2;Lk=np.exp(-.5*(X[:,2]-X[:,2].min())+pri);bb=np.unique(X[:,1]);pb=np.array([Lk[X[:,1]==b].sum() for b in bb]);pb/=pb.sum();mb=pb@bb;sb=(pb@(bb-mb)**2)**.5;B=m2/(M1+m2);phi=(1-mb)*B;ephi=sb*B
            for nm,par in(('zero point 0.048',.3819+.048),('no zero point',.3819)):
                DM=5*np.log10(100/par);MB=Bm-4.1*EBV-DM;MG=G-2.5*EBV-DM
                def line(tag,MB2,MG2,mm):
                    r=10**(-.4*(MB2-MB));rg=10**(-.4*(MG2-MG));t,s,x=(np.interp(mm,o[:,0],o[:,j]) for j in(1,2,3));es=(rg/(1+rg)-phi)/ephi;print(f'M1 {M1} m2 {m2:.2f} {tag} {nm}: blue light expected {r:.3f}, measured {t:+.3f} sd {s:.3f} -> {(r-t)/s:.1f} sigma, largest of 18 {x:+.3f} | G share expected {rg/(1+rg):.3f}, sky {phi:+.3f}+-{ephi:.3f} -> {es:.1f} sigma');return[M1,round(m2,3),round(r,3),t,s,round((r-t)/s,1),x,round(rg/(1+rg),3),round(phi,3),round(ephi,3),round(es,1)]
                a=line('one star ',mag(m2,1),mag(m2,2),m2)
                if par>.4:w.writerow(a)
                line('equal pair',mag(m2/2,1)-.753,mag(m2/2,2)-.753,max(m2/2,.98))
