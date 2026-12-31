"""Clock of pair 1 in TESS: does it swing with the orbit of the two pairs around each other? Shifts every 3.4 d, then a search for a circle of 15-400 d; shuffled and planted tests"""
import numpy as np,two
from multiprocessing import Pool
D=np.load('d/lc28.npz'); P1,P2=two.S['28161']['P']; t,y,e,s=D['t'],D['y'],D['e'],D['s']; p2=((t-6000)/P2)%1; k=~(((p2>.25)&(p2<.41))|((p2>.78)&(p2<.94))) ; t,y,e,s=t[k],y[k],e[k],s[k]; NH=8
def H(t,P): x=2*np.pi*(t[:,None]-6000)/P*np.arange(1,NH+1); return np.c_[np.cos(x),np.sin(x)]
def lsq(M,y,w0):
    w=w0.copy()
    for _ in range(8): c=np.linalg.lstsq(M*w[:,None],y*w,rcond=None)[0]; z=(y-M@c)*w0; w=w0/(1+(z/2.5)**2)
    return c,w
def pfit(P): M=np.c_[H(t,P),np.ones(len(t))]; c,w=lsq(M,y,1/e); z=(y-M@c)/e; return np.log1p((z/2.5)**2).sum(),P
def shifts(yy,P):
    M=np.c_[H(t,P),np.ones(len(t))]; c,w=lsq(M,yy,1/e); j=np.arange(1,NH+1)*2*np.pi/P; d=-H(t,P)@np.r_[c[NH:2*NH]*j,-c[:NH]*j]; d=-(H(t,P)@np.r_[c[NH:2*NH]*j,-c[:NH]*j]); f=H(t,P)@c[:2*NH]; b=np.floor(t/3.4).astype(int); R=[]
    for u in np.unique(b):
        q=b==u
        if q.sum()<45: continue
        A=np.c_[np.ones(q.sum()),f[q],d[q]]; cc,w=lsq(A,yy[q],1/e[q]); C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); R.append((t[q].mean(),cc[2]*1440,C[2,2]**.5*1440))
    return np.array(R).T
FR=np.arange(1/400,1/15,1/2700/6)
def scan(a):
    T,v,s=a; w=1/s**2; x=(T-9500)/1000; B=np.c_[np.ones(len(T)),x,x*x]*np.sqrt(w)[:,None]; Q=np.linalg.qr(B)[0]; r=v*np.sqrt(w); r=r-Q@(Q.T@r); o=[]
    for f in FR:
        A=np.c_[np.cos(2*np.pi*f*T),np.sin(2*np.pi*f*T)]*np.sqrt(w)[:,None]; A=A-Q@(Q.T@A); c=np.linalg.solve(A.T@A,A.T@r); o.append((c@(A.T@r),np.hypot(*c)))
    return np.array(o),(r**2).sum()
if __name__=='__main__':
    with Pool(9) as p:
        P=min(p.map(pfit,np.arange(1.03355,1.03370,.000002)))[1]; T,v,s=shifts(y,P); print('pair 1 period in TESS %.6f d;'%P,len(T),'pieces, error %.1f min, scatter %.1f min'%(np.median(s),1.4826*np.median(np.abs(v-np.median(v)))))
        x=np.median(np.abs(v-np.median(v)))*1.4826; k=np.abs(v-np.median(v))<6*x; T,v,s=T[k],v[k],s[k]; s=np.hypot(s,.5); o,c0=scan((T,v,s)); j=np.argsort(-o[:,0]); L=[]
        for i in j:
            if all(abs(FR[i]-FR[m])>1/2700 for m in L): L.append(i)
            if len(L)==6: break
        print('chi2 without %.0f for %d; best:'%(c0,len(T)),' | '.join('%.1f d gain %.0f, %.1f min'%(1/FR[i],o[i,0],o[i,1]) for i in L)); g=np.random.default_rng(1); Nn=np.array([z[0][:,0].max() for z in p.map(scan,[(T,v[q],s[q]) for q in [g.permutation(len(T)) for _ in range(100)]])]); print('shuffled best gain: median %.0f, 95%% %.0f, max %.0f'%(np.median(Nn),np.percentile(Nn,95),Nn.max()))
        th=np.percentile(Nn,95); r0=v
        for PP in (30,45,60,80,110,160,230):
            for K in (1,1.5,2,3,4,6):
                q=[(T,v[(w:=g.permutation(len(T)))]+K*np.sin(2*np.pi*T/PP+g.random()*6.28),s[w]) for _ in range(27)]; f=np.mean([z[0][:,0].max()>th and abs(FR[z[0][:,0].argmax()]-1/PP)<1/1500 for z in p.map(scan,q)])
                if f>.9: print('  planted %d d: found from %.1f min'%(PP,K)); break
            else: print('  planted %d d: not found up to 6 min'%PP)
    np.savetxt('clock1_28161.csv',np.c_[T,v,s],fmt='%.3f',delimiter=',',header='time,shift_min,err_min',comments='')
