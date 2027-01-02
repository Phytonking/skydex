"""2026 in detail: ATLAS and ASAS-SN with one tilt and common shifts; halves; whole nights drawn again; random false clocks; planted eclipses in the quiet years."""
import numpy as np
from multiprocessing import Pool
from season import *
DIL=.16;yr=lambda t:2014.94+t/365.25
AT=bins(*atlas());AS=bins(*asas())
def joint(sets):
    z=None
    for B,dl in sets:
        if len(B)<4:continue
        c=chi(B,dl,scat(B) if (len(B)>20) else .025);z=c if z is None else [z[0]+c[0],z[1]+c[1]]
    return z
def res(z):
    q=z[0].min(1)+z[1].min(1);i=q.argmin();return I[i],MID[i],SH[z[0][i].argmin()],SH[z[1][i].argmin()],q.min(),z[0][0,0]+z[1][0,0],*rng(q)
def cut(B,a,b):y=yr(B[:,0]);return B[(y>=a)&(y<b)]
def boot(s):
    g=np.random.default_rng(s);o=[]
    for B,d in((cut(AT,2026,2027),1.),(cut(AS,2026,2027),DIL)):
        n=np.floor(B[:,0]);u=np.unique(n);o.append((np.concatenate([B[n==v] for v in g.choice(u,len(u))]),d))
    sc=[scat(cut(AT,2026,2027)),scat(cut(AS,2026,2027))];z=None
    for (B,d),s_ in zip(o,sc):c=chi(B,d,s_);z=c if z is None else [z[0]+c[0],z[1]+c[1]]
    return res(z)[:4]
def fake(s):
    """quiet years 2018-2021, clock shifted at random by 0.7 to 4 days; drop in misfit and the depth found"""
    g=np.random.default_rng(s);h=g.uniform(.7,4.);o=[]
    for B,d in((cut(AT,2026,2027),1.),(cut(AS,2026,2027),DIL)):
        C=B.copy();C[:,0]+=h;o.append((C,d))
    # drop the real eclipses first
    o=[(C[(abs(dt(C[:,0]-h)[0])>.4)&(abs(dt(C[:,0]-h)[1])>.4)],d) for C,d in o];r=res(joint(o));return r[1],r[5]-r[4]
def plant(a):
    s,k=a;g=np.random.default_rng(s);y=int(g.choice([2018,2019,2020,2021]));sa,sb=g.uniform(-.1,.1,2);o=[]
    for B,d in((cut(AT,y,y+1),1.),(cut(AS,y,y+1),DIL)):
        C=B.copy();x=dt(C[:,0]);C[:,1]-=d*(L(k,x[0]-sa)+L(k,x[1]-sb));o.append((C,d))
    r=res(joint(o));return r[1],r[2]-sa,r[3]-sb
if __name__=='__main__':
    f=lambda r:'tilt %.2f (%.2f-%.2f) depth at the middle %.3f shifts A %+.2f B %+.2f d, misfit %.1f against %.1f without eclipses'%(r[0],r[6],r[7],*r[1:6])
    for nm,a,b in(('2025',2025,2026),('2026',2026,2027),('2026 January-June',2026,2026.5),('2026 July-December',2026.5,2027)):
        A,S=cut(AT,a,b),cut(AS,a,b);print(nm,'ATLAS+ASAS-SN:',f(res(joint([(A,1.),(S,DIL)]))));print('    ATLAS alone:',f(res(joint([(A,1.)]))));print('    ASAS-SN alone:',f(res(joint([(S,DIL)]))))
    A,S=cut(AT,2026,2027),cut(AS,2026,2027);z=joint([(A,1.),(S,DIL)]);q=z[0].min(1)+z[1].min(1)
    for v in(82.,83.,84.,85.,86.,87.,88.):i=list(I).index(v);print('   2026 with tilt %.0f (depth %.3f): misfit +%.1f'%(v,MID[i],q[i]-q.min()))
    for dl in(.12,.2,.24):print('   dilution %.2f:'%dl,f(res(joint([(A,1.),(S,dl)]))))
    with Pool(8) as p:
        b=np.array(p.map(boot,range(160)));print('nights drawn again: depth %.3f (%.3f to %.3f), 95%% above %.3f; shift A %+.3f +- %.3f B %+.3f +- %.3f'%(*np.percentile(b[:,1],[50,16,84,5]),b[:,2].mean(),b[:,2].std(),b[:,3].mean(),b[:,3].std()))
        k=np.array(p.map(fake,range(300)));print('random false clocks (300): median depth %.3f, 95%% below %.3f, largest %.3f; gain in misfit 95%% below %.1f, largest %.1f (real %.1f)'%(np.median(k[:,0]),np.percentile(k[:,0],95),k[:,0].max(),np.percentile(k[:,1],95),k[:,1].max(),res(z)[5]-res(z)[4]))
        for v in(83.,84.5,86.,87.25):i=list(I).index(v);h=np.array(p.map(plant,[(s,i) for s in range(120)]));print('planted depth %.3f in 2018-2021: found %.3f (%.3f to %.3f), shifts off by %.3f d (68%%)'%(MID[i],*np.percentile(h[:,0],[50,16,84]),np.percentile(abs(h[:,1:]),68)))
    # the finding's window average with our tilt and shifts at its own five ATLAS points
    import pandas as pd
    a=pd.concat([pd.read_csv(f'entry/atlas_clean_primary_part{i}.csv') for i in(1,2)]);a=a[(a.year==2026)&(a.dtmin<.15)];i=int(np.argmin(q));x=dt(a.bjd.to_numpy()-2457000);sa,sb=res(z)[2:4];m=L(i,x[0]-sa)+L(i,x[1]-sb);print('the finding\'s five ATLAS readings: average drop measured %.3f, expected from our fit %.3f, expected without shifts %.3f'%((-a.du/21827).mean(),m.mean(),(L(i,x[0])+L(i,x[1])).mean()),'offsets (d)',np.round(np.where(abs(x[0])<abs(x[1]),x[0],x[1]),3))
