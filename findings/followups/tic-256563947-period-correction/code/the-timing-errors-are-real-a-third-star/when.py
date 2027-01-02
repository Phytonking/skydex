"""When was the closest approach? Eclipse times alone against Gaia alone; then direction and size."""
from alone import *
PS=(1900,2000,2200,2500,3000,4000,6000)
def prof(a):
    kind,T=a;o=None
    for P in PS:
        f=(lambda e:tim((P,e,T))) if kind=='t' else (lambda e:G.lnl((P,e,T),SG)+G0-L0)
        for e in np.r_[np.arange(0,.9,.1),.92]:
            c=f(e)
            if o is None or c<o[0]:o=(c,P,e)
    return o
if __name__=='__main__':
    Ts=np.arange(-300,3700,25.)
    with Pool(8) as p:A=p.map(prof,[('t',T) for T in Ts],4);B=p.map(prof,[('g',T) for T in Ts],4)
    for nm,Q in(('eclipse times',A),('Gaia',B)):
        c=np.array([q[0] for q in Q]);i=c.argmin();red=max(1,c[i]/(45 if nm[0]=='e' else 80));k=c<c[i]+4*red;print('%s alone: closest approach best at %d (chi2 %.1f, P %d, e %.2f); within 2 sigma:'%(nm,Ts[i],c[i],Q[i][1],Q[i][2]),' '.join('%d'%t for t in Ts[k]))
    np.save('when.npy',np.c_[Ts,[q[0] for q in A],[q[0] for q in B]])
    print('direction and size at one period each:')
    for P in(2000,2300,2700,3200,4000):
        a=best(lambda q:tim((P,q[0],2000+q[1]*P)));x=(P,a.x[0],2000+a.x[1]*P);z=tim(x,full=True)[1];b=best(lambda q:G.lnl((P,q[0],2000+q[1]*P),SG));y=(P,b.x[0],2000+b.x[1]*P);zz=G.lin(y,SG)[0];el=elements(zz);c=best(lambda q:tim((P,q[0],2000+q[1]*P))+G.lnl((P,q[0],2000+q[1]*P),SG));u=(P,c.x[0],2000+c.x[1]*P);zc=tim(u,full=True);z2=G.lin(u,SG)[0];e2=elements(z2)
        W=lambda z:np.degrees(np.arctan2(z[2],z[3]))%360
        print('P %d | times: e %.2f Tp %.0f direction %.0f size %.2f | Gaia: e %.2f Tp %.0f direction %.0f (or +180) size %.2f tilt %.0f | one clock: e %.2f Tp %.0f direction %.0f / %.0f size %.2f / %.2f, times %.1f'%(P,x[1],x[2]-P,W(z),np.hypot(z[2],z[3])*60/499.005,y[1],y[2]-P,el[2],el[0]/zz[2]*np.sin(np.radians(el[1])),el[1],u[1],u[2]-P,W(zc[1]),e2[2],np.hypot(*zc[1][2:4])*60/499.005,e2[0]/z2[2]*np.sin(np.radians(e2[1])),zc[0]))
