"""Chart: Gaia's 45 single speeds of TIC 259168350 against the turn of the wide orbit (1300 d), joint fit, and the motion the pair would have."""
import numpy as np,wide as w
q=[np.log(3.55),.29,-1.2,3.05,.7,.83,2.14,9,1.13];al=np.arange(w.NA);av=np.arange(w.NV);q=min((w.fit((q[:2]+[T]+q[3:4]+[O,s*.83]+q[6:],.231,1e-4,al,av,'ave')) for s in(1,-1) for T in(-1.2,0,1.2) for O in(0.,1.5,3,4.5)),key=lambda r:r[0])[1]
P,e,T,om=np.exp(q[0]),q[1],q[2],q[3]
def m(x):E=w.kepler(2*np.pi*x,e);n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(n+om)+e*np.cos(om)
x=((w.V[0]-T)/P)%1;W=w.V[2]**-2.;g=np.average(w.V[1]-q[7]*m(x),weights=W);h=np.linspace(0,1,101);KP=2*np.pi*q[8]*w.KM/P/np.sqrt(1-e*e);print('P',P*365.25,'e',e,'centre',g,'K3',q[7],'KP',KP,'ratio',q[7]/KP)
for n,X,Y in(('pts',x,w.V[1]),('third',h,g+q[7]*m(h)),('pair',h,g-KP*m(h))):np.savetxt(f'c_{n}.csv',np.c_[X,Y],delimiter=',',header='turn,speed',comments='',fmt='%.4f')
