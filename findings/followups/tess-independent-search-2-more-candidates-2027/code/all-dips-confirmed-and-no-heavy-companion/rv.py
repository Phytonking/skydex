"""Gaia's own speeds: how heavy could a companion on this clock be? Round orbit at the transit clock; visits drawn at random; same fit at other clocks as a control"""
import csv,numpy as np
from cfg import S as CF,N
R=list(csv.DictReader(open(f'd/rv_{N}.csv'))); A=np.array([(float(r['obs_time_rv'])-1802.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in R if r['radial_velocity'] not in('','NaN')]); t,v,e=A.T; k=abs(v-np.median(v))<6*1.4826*np.median(abs(v-np.median(v))); t,v,e=t[k],v[k],e[k]
j=np.sqrt(max((1.4826*np.median(abs(v-np.median(v))))**2-np.median(e)**2,0)); W=1/(e*e+j*j)
def K(P,T0,t=t,v=v,W=W): X=np.c_[np.ones(len(t)),-np.sin(2*np.pi*(t-T0)/P)]; C=np.linalg.inv((X*W[:,None]).T@X); z=C@((X*W[:,None]).T@v); return z[1],C[1,1]**.5
k0,s0=K(CF['P'],CF['T0']); r=np.random.default_rng(1); b=[]
for _ in range(3000): i=r.integers(0,len(t),len(t)); b.append(K(CF['P'],CF['T0'],t[i],v[i],W[i])[0])
o=np.array([K(CF['P']*f,CF['T0']+x)[0] for f in np.linspace(.8,1.25,60) for x in np.linspace(0,CF['P'],8)[:-1]]); up=k0+1.645*max(np.std(b),s0,o.std()); up=max(up,1.645*max(np.std(b),s0)); mj=lambda k:k/28.4329e-3*(CF['M'])**(2/3)*(CF['P']/365.25)**(1/3)
print(N,len(t),'visits, scatter %.2f km/s, own error %.2f; swing %.2f +- %.2f km/s (random visits %.2f, other clocks %.2f); below %.2f km/s -> below %.0f Jupiters (95%%, round orbit, small companion)'%(1.4826*np.median(abs(v-np.median(v))),np.median(e),k0,s0,np.std(b),o.std(),up,mj(up)))
