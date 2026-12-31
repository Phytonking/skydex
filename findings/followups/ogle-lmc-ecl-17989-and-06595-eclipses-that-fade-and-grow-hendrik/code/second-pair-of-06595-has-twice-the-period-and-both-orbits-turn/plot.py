"""Mean depth of both eclipses of 06595's pair 2 by year, V-shaped dips at the places given by the joint orbit; wrong places as control"""
import numpy as np,orb06 as O,trk as K,dep6,contextlib,io,unseen as U
q=np.load('d/bestj.npy'); P=O.P0
def meas(t,r,s,off=0):
    Y=1995.8+np.median(t)/365.25; _,a,_,b=dep6.d(q,max(Y,2002)); o=[]
    for c in ((a+off)%1,(b+off)%1):
        p=((t-6000)/P)%1; v=K.V(p,c); k=np.abs((p-c+.5)%1-.5)<.12
        if (v>.3).sum()<2: o.append((np.nan,np.nan,0)); continue
        X=np.c_[np.ones(k.sum()),-v[k]]; w=np.ones(k.sum())
        for _ in range(12): c1=np.linalg.lstsq(X*w[:,None],r[k]*w,rcond=None)[0]; z=r[k]-X@c1; w=1/(1+(z/s/3)**2)
        o.append((c1[1],np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))[1,1]**.5*s,(v>.3).sum()))
    return Y,o
def run(nm,t,r,s,e,scale=1,out=None):
    yr=1995.8+t/365.25
    for lo,hi in zip(e[:-1],e[1:]):
        k=(yr>=lo)&(yr<hi)
        if k.sum()<20: continue
        z=r[k]-np.median(r[k]); Y,o=meas(t[k],z,s); g=np.array([x for x in o if x[2]>1])/np.array([scale,scale,1]); W=[x[0]/scale for f in (.15,.25,.35,.6,.7) for x in meas(t[k],z,s,f)[1] if x[2]>1]
        m=(g[:,0]/g[:,1]**2).sum()/(1/g[:,1]**2).sum(); er=(1/g[:,1]**2).sum()**-.5; print('%-6s %.1f-%.1f'%(nm,lo,hi),' | '.join('%.1f+-%.1f%% (%d)'%tuple(x) for x in g),'| mean %.1f+-%.1f | wrong places: median %.1f, scatter %.1f'%(m,er,np.nanmedian(W),np.nanstd(W))); out.append((Y,m))
R={}
for n in('macho','ogle','tess'): R[n]=[]
with contextlib.redirect_stdout(io.StringIO()): tm,rm=U.macho()
run('MACHO',tm,rm,U.mad(rm),(1992,1996.5,2001),out=R['macho']); run('OGLE',K.t,K.r,K.mad(K.r[K.yr<2022]),(2001,2005.6,2009.6,2011.6,2012.6,2014.6,2016.6,2018.6,2020.5,2022.9,2023.4,2025),out=R['ogle'])
z=np.load('d/tess06.npz'); run('TESS',z['t'],z['y'],13.,(2018,2020,2022,2024.5,2027),scale=.8,out=R['tess'])
for n in R: open(f'p_{n}.csv','w').write('x,y\n'+''.join('%.2f,%.1f\n'%v for v in R[n]))
