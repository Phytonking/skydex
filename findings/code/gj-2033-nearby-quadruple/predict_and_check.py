import sys,math,csv,numpy as np; sys.path[:0]=['lib','wob']; from f import *
S=setup('3177244255271333248',.18,False); X=np.load('wob/post_B.npy'); rng=np.random.default_rng(0); out={2026.9:[],2027.7:[],2028.7:[],2031:[]}
for x in X[rng.integers(0,len(X),600)]:
    P,e,T=x[0],x[1],x[2]-2017.5; q=model([math.log(P),e,T],S); c=q[3]; B,G,A,F=c[-4:]; m2=x[6]; arel=(.43+m2)/m2
    for y in out:
        t=y-2017.5; E=O.kepler(2*np.pi*np.array([((t-T)/P)%1]),e)[0]; u,v=math.cos(E)-e,math.sqrt(1-e*e)*math.sin(E); de,dn=-(B*u+G*v)*arel,-(A*u+F*v)*arel; out[y].append((math.hypot(de,dn),math.degrees(math.atan2(de,dn))%360))
for y,v in out.items(): v=np.array(v); print(y,'sep',np.round(np.percentile(v[:,0],[2.5,16,50,84,97.5])),'PA',np.round(np.percentile(v[:,1],[2.5,16,50,84,97.5])))
P,e,T=[np.median(X[:,k]) for k in(0,1)]+[np.median(X[:,2])-2017.5]; d=S[0]; _,_,_,c,r,_=model([math.log(P),e,T],S); M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); orb=M[:,-4:]@c[-4:]; w=csv.writer(open('wob/chart.csv','w')); w.writerow(['group','year','shift_mas'])
for t,o,x in zip(d['t'],orb,r): w.writerow(['Gaia visits',round(t+2017.5,4),round(o+x,3)])
for t,o in zip(d['t'],orb): w.writerow(['Orbit model',round(t+2017.5,4),round(o,3)])
print('rms',np.std(r),'max',abs(r).max(),'orbit range',orb.min(),orb.max(),len(r))
# no-periastron checks: drop a third of visits
for k in range(3):
    g=np.arange(len(d['t']))%3!=k; d2={q:v[g] for q,v in d.items()}; b=max(((lp(th,(d2,S[1][g],False)),th) for th in ([math.log(p),ee,T+dt] for p in np.linspace(10,20,21) for ee in np.linspace(.55,.85,13) for dt in(-.04,0,.04))),key=lambda z:z[0]); q=lp(b[1],(d2,S[1][g],False),True); print('drop third',k,'P',round(q[1],1),'e',round(q[2],2),'a',round(q[4],1),'m2',round(mass(q[4],q[1],q[6],.43),3))
Y=np.load('wob/post_A.npy'); print('A',np.round(np.median(Y,0),3))
