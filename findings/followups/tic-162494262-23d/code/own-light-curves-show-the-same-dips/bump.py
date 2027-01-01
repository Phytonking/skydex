"""The light looks too bright about 5 hours beside the dips: real, or made by the noise model following the dips? (1) take the fitted dips out of the light and measure again; (2) plant such dips at 200 other clocks and look beside them. Also odd and even dips with errors, and planted dips: does the right depth come back?"""
import pickle,numpy as np,dips as D
from size import tr
R=[r for r in pickle.load(open('d/scan.pkl','rb')) if r[1]=='mid']; m=(.0314,.47,5.84); E=[]
for s,_,cs,a,g,e,p,t,y in R: K=np.linalg.inv(D.cov(t,p)+4e6); sg=1.4826*np.nanmedian(np.abs(g-np.nanmedian(g))); E.append((t,y,p,sg,K,np.isfinite(g),cs))
def at(Y,T,ret=False):
    a=b=0;n=0
    for (t,_,p,sg,K,ok,cs),y in zip(E,Y):
        for x in T+D.P*np.arange(-80,90):
            if t[0]<x<t[-1] and ok[np.argmin(np.abs(cs-x))]: v=-D.sbin(t-x); w=v@K; d=(w@y)/(w@v); a+=d/sg**2; b+=1/sg**2; n+=1
    return (a/b,b**-.5,n) if n else (np.nan,)*3
Y=[e[1] for e in E]; C=[y+sum(tr(t-x,*m) for x in D.T0+D.P*np.arange(-60,80)) for t,y,*_ in E]
for h in (-6,-5,-4,4,5,6): a=at(Y,D.T0+h/24); b=at(C,D.T0+h/24); print('%+d h: as seen %.0f +- %.0f ppm; with the dips taken out %.0f'%(h,a[0],a[1],b[0]))
r=np.random.default_rng(2); O=[]
for T in D.T0+r.uniform(.6,D.P-.6,200):
    Z=[c-sum(tr(t-x,*m) for x in T+D.P*np.arange(-80,90)) for c,(t,*_) in zip(C,E)]; O.append([at(Z,T)[0]-at(C,T)[0]*0]+[at(Z,T+h/24)[0]-at(C,T+h/24)[0] for h in (-5,5)]+[at(C,T)[0],at(C,T)[1]])
O=np.array(O); print('200 planted clocks: depth back %.0f ppm, scatter %.0f (error we use %.0f); made beside the dips by the method: %.0f at -5 h, %.0f at +5 h'%(np.nanmedian(O[:,0]),np.nanstd(O[:,0]),np.nanmedian(O[:,4]),np.nanmedian(O[:,1]),np.nanmedian(O[:,2])))
for lab,o in (('even',0),('odd',1)):
    a=b=n=0
    for (t,y,p,sg,K,ok,cs) in E:
        for j in range(-60,80):
            x=D.T0+j*D.P
            if (j%2)==o and t[0]<x<t[-1] and ok[np.argmin(np.abs(cs-x))]: v=-D.sbin(t-x); w=v@K; a+=(w@y)/(w@v)/sg**2; b+=1/sg**2; n+=1
    print(lab,'dips: %.0f +- %.0f ppm (%d)'%(a/b,b**-.5,n))
