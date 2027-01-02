"""One outer orbit for Gaia positions and TESS eclipse times of TIC 198487336. Period scanned. q = share of the pair's true motion that Gaia's centre of light shows (1 if the third star is dark).
Inside each fit: path, parallax (positions); clock zero, rate and gap (times)."""
import pickle,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from outer import S as Sky,kepl,load,elements
T0,PB,E=[o for n,r,o in pickle.load(open('times.pkl','rb')) if r==2.][0]
def sect():
    L=[]
    for h,R in enumerate(E):
        ss=sorted({r[0] for r in R});v=np.concatenate([[r[2]*1440-np.median([q[2]*1440 for q in R if q[0]==s]) for r in R if r[0]==s] for s in ss]);sg=1.48*np.median(abs(v))*1.1
        for s in ss:
            x=np.array([(T0+(r[1]+h*.5)*PB,r[2]*1440) for r in R if r[0]==s]);m=np.median(x[:,1]);x=x[abs(x[:,1]-m)<4*sg];L.append((x[:,0].mean(),x[:,1].mean(),np.hypot(sg/len(x)**.5,.15),h,s))
    return np.array(L)
L=sect();G=Sky(load('X','d/tic'));SG=.01
def parts(q,P,y=None,yt=None,full=False,ttv=True):
    """q: e, Tp/P, w, cos i, node, a (au), light factor"""
    e,f,w,ci,O,a,k=q;y=G.y if y is None else y;yt=L[:,1] if yt is None else yt;Tp=2000+f*P;X,Y=kepl(2*np.pi*(G.t-Tp)/P,e);cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    no=(cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y;ea=(cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y
    A=G.X.copy();A[:,2]+=k*a*(ea*G.s+no*G.c);W=1/np.hypot(G.e,SG);z=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0];r=(y-A@z)*W
    X,Y=kepl(2*np.pi*(L[:,0]-Tp)/P,e);d=a*np.sqrt(1-ci*ci)*499.005/60*(X*sw+Y*cw);B=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]];v=1/L[:,2];u=np.linalg.lstsq(B*v[:,None],(yt-d)*v,rcond=None)[0];rt=(yt-d-B@u)*v
    c=(r**2).sum(),(rt**2).sum();return c[0]+c[1] if not full else (*c,z,r/W,rt/v,d,u)
def solve(P,dark,st,y=None,yt=None,it=2500):
    def f(x):
        q=np.r_[x,1.] if dark else x
        if not(0<=q[0]<.9 and abs(q[3])<1 and q[5]>0 and 0<q[6]<=1):return 1e9
        return parts(q,P,y,yt)
    b=None
    for s in st:
        s=np.array(s[:6] if dark else s,float)
        for _ in range(2):
            d=np.array([.1,.06,.4,.1,.15,s[5]*.2,-.15])[:len(s)];r=minimize(f,s,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([s,s+np.diag(d)]),maxiter=it,xatol=1e-4,fatol=1e-3,adaptive=True));s=r.x
        if b is None or r.fun<b.fun:b=r
    return b
def starts(P):
    o=[]
    for e in(.1,.45):
        for f in np.arange(0,1,.2):
            z=G.lin((P,e,2000+f*P),SG)[0];el=elements(z)
            for p in(0,np.pi):o.append([e,f,np.radians(el[2])+p,np.cos(np.radians(el[1])),np.radians(el[3])+p,min(5,max(.05,el[0]/z[2])),.95])
    return o
def one(a):
    P,dark=a;st=sorted(starts(P),key=lambda s:parts(s,P))[:6];r=solve(P,dark,st);q=np.r_[r.x,1.] if dark else r.x;c=parts(q,P,full=True);return P,dark,r.fun,c[0],c[1],c[2][2],*q
if __name__=='__main__':
    B=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]];u=(L[:,0]-3000)/1000;ch=lambda A:(((L[:,1]-A@np.linalg.lstsq(A/L[:,2:3],L[:,1]/L[:,2],rcond=None)[0])/L[:,2])**2).sum()
    print('times: steady clock chi2 %.1f for %d, with a bend %.1f'%(ch(B),len(L)-3,ch(np.c_[B,u*u])));W=1/np.hypot(G.e,SG);z=G.lin(None,SG);print('positions: no orbit chi2 %.1f for %d passes'%(((z[1]*W)**2).sum(),len(G.y)))
    with Pool(9) as p:R=p.map(one,[(P,d) for P in(1200,1400,1600,1800,2000,2200,2400,2700,3000,3500,4200,5000,6500,9000) for d in(1,0)],1)
    pickle.dump(R,open('long.pkl','wb'))
    for r in R:print('P %5.0f %s total %.1f = positions %.1f + times %.1f | parallax %.3f e %.2f w %.0f i %.0f node %.0f a %.3f au light factor %.2f'%(r[0],('light free','third dark')[r[1]],*r[2:6],r[6],np.degrees(r[8])%360,np.degrees(np.arccos(r[9])),np.degrees(r[10])%360,r[11],r[12]))
