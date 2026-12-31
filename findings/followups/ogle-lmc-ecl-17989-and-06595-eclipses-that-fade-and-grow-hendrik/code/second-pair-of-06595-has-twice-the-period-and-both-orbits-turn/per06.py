"""06595, pair 2: one eclipse per 2.65 d, or two eclipses per 5.30 d? Dense OGLE light since late 2022, pair 1 as a smooth shape fitted together with pair 2 (both folded at 2 x 2.64970858 d)"""
import numpy as np,two
P1,P2=two.S['06595']['P']; t,y,e=two.ogle('06595'); yr=1995.8+t/365.25; F=-100*(1-10**(-.4*y)); mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def lin(p,n):
    q=(p%1)*n; i=np.floor(q).astype(int); f=q-i; M=np.zeros((len(p),n)); r=np.arange(len(p)); np.add.at(M,(r,i%n),1-f); np.add.at(M,(r,(i+1)%n),f); return M
def joint(k,P,n1=60,n2=80,it=15):
    A=np.c_[lin((t[k]-6000)/P1,n1),lin((t[k]-6000)/P,n2)]; w=np.ones(k.sum()); R=1e-2*np.eye(n1+n2)
    for _ in range(it): W=A*w[:,None]**2; c=np.linalg.solve(W.T@A+R,W.T@F[k]); z=F[k]-A@c; s=mad(z); w=1/np.sqrt(1+(z/2.5/s)**2)
    b=c[n1:]; return c[:n1]+np.median(b),b-np.median(b),z,s,(np.log1p((z/2.5/s)**2)).sum()
if __name__=='__main__':
    k=yr>2022.9; print('points',k.sum(),'nights',len(np.unique(np.floor(t[k]))))
    for m,n2 in ((1,80),(2,160)):
        a,b,z,s,_=joint(k,m*P2,60,n2); print('period %.5f scatter %.2f%%'%(m*P2,s)); np.save(f'd/sh{m}.npy',np.array([a,np.r_[b]],dtype=object),allow_pickle=True)
        for i in range(0,n2,20): print('   phase %.3f'%(i/n2),' '.join('%5.1f'%v for v in b[i:i+20]))
    E=lambda m,h=.012:0
    a,_,_,_,_=joint(k,P2); r=F-two.np.interp(((t-6000)/P1)%1,np.arange(60)/60,a,period=1); r-=np.median(r[k])
    cyc=np.round((t-6000)/P2-.803).astype(int); d=((t-6000)/P2-.803+.5)%1-.5
    print('nights inside the dip since 2022.9: cycle, parity, phase from centre, light')
    for par in (0,1):
        j=k&(np.abs(d)<.012)&(cyc%2==par); print('  parity',par,'n',j.sum(),'cycles',len(np.unique(cyc[j])),'median %.2f'%np.median(r[j]),'per cycle',[round(float(np.median(r[j&(cyc==c)])),1) for c in np.unique(cyc[j])])
    for x in np.arange(-.09,.0901,.01):
        o=[]
        for par in (0,1): j=k&(np.abs(d-x)<.005)&(cyc%2==par); o.append('%6.2f+-%.2f (%d)'%(np.median(r[j]),1.25*mad(r[j])/max(j.sum(),1)**.5,j.sum()) if j.sum()>2 else '   -   ')
        print('  %.2f'%x,*o)
