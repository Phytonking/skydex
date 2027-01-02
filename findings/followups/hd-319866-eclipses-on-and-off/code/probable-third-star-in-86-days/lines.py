"""Chart data, error of the period, second aperture, dates of the next steps."""
import numpy as np,pickle,datetime
from scipy.optimize import minimize
import kep
from kep import *
from escan import tim
from mass import model,c2,job
# the eclipse times from the larger aperture
O=[o for o in pickle.load(open('clean.pkl','rb')) if o[1]==2.5];Z=np.array([(o[0],j,x[0],x[1]) for o in O for j in(0,1) for x in o[4][j][2]])
s0=kep.S.copy();j0=kep.J.copy();t0=t.copy()
import escan
print('aperture 2.5: eclipses',len(Z),end=' | ')
yy=np.full(len(y),np.nan)
for i in range(len(y)):
    k=np.where((Z[:,0]==s0[i])&(Z[:,1]==j0[i])&(abs(Z[:,2]-t0[i])<.01))[0]
    if len(k):yy[i]=Z[k[0],3]
m=np.isfinite(yy);print('matched',m.sum(),'difference of times %.2f min rms'%(yy-y)[m].std())
yy=np.where(m,yy,y)
for P0 in(76.55,85.84,97.54,112.9):
    b=min((tim(P0+d,e,T,yy=yy),P0+d,e,T) for d in np.arange(-.5,.51,.1) for e in(.45,.6,.75) for T in np.arange(3788.5,3798,1.));print('  %.1f d: misfit %.1f'%(P0,b[0]),end='')
print()
# error of the period, from the scatter really seen
b=[(P,min(minimize(lambda x:tim(P,.6 if not .3<x[0]<.85 else x[0],x[1]),[e,T],method='Nelder-Mead',options=dict(maxiter=150)).fun for e in(.55,.7) for T in(3792.,3794.))) for P in np.arange(85.5,86.21,.05)]
c0=min(x[1] for x in b);dof=len(y)-12-8;f=max(1,c0/dof);print('period: misfit',' '.join('%.2f:%.1f'%x for x in b),'| within +1 (+4):',[round(x[0],2) for x in b if x[1]<c0+1],[round(x[0],2) for x in b if x[1]<c0+4])
# physical orbit, pair 8 suns, third 1.0 suns, e 0.6
_,c,x=job((.6,1.0,8.));print('physical orbit misfit %.1f'%c,np.round(x,3))
g=model(x[0],.6,x[1],x[2],x[3],x[4],x[5],1.0,8.)
U=[(s,j) for s in np.unique(S) for j in(0,1)];off={}
for u in U:k=(S==u[0])&(J==u[1]);off[u]=np.mean((y-g)[k])
d=np.array([y[i]-off[(S[i],J[i])] for i in range(len(y))]);ph=((t-x[1])/x[0]+.5)%1-.5
for n,j in(('main',0),('second',1)):
    k=np.where(J==j)[0];k=k[np.argsort(ph[k])]
    with open(f'c_{n}.csv','w') as h:h.write('place,late\n'+''.join('%.4f,%.3f\n'%(ph[i],d[i]) for i in k))
G=np.linspace(-.5,.5,401);T_=kep.t
import mass
mass.t=x[1]+G*x[0];v=model(x[0],.6,x[1],x[2],x[3],x[4],x[5],1.0,8.)
open('c_fit.csv','w').write('place,late\n'+''.join('%.4f,%.3f\n'%(a,b) for a,b in zip(G,v)))
print('step: model lowest %.2f at %+.1f d, highest %.2f at %+.1f d'%(v.min(),G[v.argmin()]*x[0],v.max(),G[v.argmax()]*x[0]),'| left over: second %.2f main %.2f min rms'%((d-g)[J==1].std(),(d-g)[J==0].std()))
for s in np.unique(S):k=S==s;print('sector %d covers place %.2f to %.2f'%(s,ph[k].min(),ph[k].max()),end='; ')
print();
for n in range(6,13):T=x[1]+n*x[0]+2457000;print('closest approach',(datetime.datetime(2000,1,1,12)+datetime.timedelta(days=T-2451545)).strftime('%d %b %Y'),end='; ')
print()
a=1/np.hypot(1,0);print('axis of wide orbit %.2f au; pair moves %.3f au = %.3f mas at 1154 pc; closest approach %.1f times the width of the pair'%((9*(85.84/365.25)**2)**(1/3),(9*(85.84/365.25)**2)**(1/3)/9,(9*(85.84/365.25)**2)**(1/3)/9*.8665,(9*(85.84/365.25)**2)**(1/3)*.4/(8*(1.4442096/365.25)**2)**(1/3)))
