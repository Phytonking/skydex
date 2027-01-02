"""Time and depth of every eclipse with one common shape; clock; other dips; the place of the second line-up."""
import numpy as np,glob,warnings
from scipy.optimize import least_squares
from astropy.io import fits
from lc import cat
warnings.filterwarnings('ignore')
T0,P=1369.32066,21.528937
EXP=lambda s:1800 if s<27 else 600 if s<56 else 200
def shape(x,w,k,ex):return np.mean([np.exp(-np.abs((x+ex/86400*u)/w)**k) for u in(-.4,-.2,0,.2,.4)],0)
def pieces(C):
    o=[]
    for s,t,f in C:
        n=np.round((t-T0)/P)
        for j in sorted(set(n)):
            x=t-T0-j*P;q=abs(x)<.4
            if (abs(x)<.08).sum()<3 or (abs(x[q])>.1).sum()<10:continue
            X,Y=x[q],f[q]/np.median(f[q][abs(x[q])>.1]);e=1.48*np.median(abs(np.diff(Y)))/2**.5;o.append((s,int(j),X,Y,max(e,2e-4)))
    return o
if __name__=='__main__':
    C=cat('tic');L=pieces(C);m=len(L)
    def res(p):
        o=[]
        for i,(s,j,X,Y,e) in enumerate(L):
            M=1-p[2+2*i]*shape(X-p[3+2*i],p[0],p[1],EXP(s));A=np.c_[M,M*X];c=np.linalg.lstsq(A,Y,rcond=None)[0];o.append(np.clip((Y-A@c)/e,-6,6))
        return np.concatenate(o)
    r=least_squares(res,np.r_[.05,2.5,[.15,.001]*m],x_scale=np.r_[.01,.3,[.01,.001]*m]);c2=2*r.cost/(len(r.fun)-len(r.x));E=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))*max(c2,1));p=r.x
    print('common shape: half width %.4f d steepness %.2f misfit per reading %.2f'%(p[0],p[1],c2))
    j=np.array([l[1] for l in L]);tt=T0+j*P+p[3::2];e=np.hypot(E[3::2],.0002)
    A=np.c_[np.ones(m),j];w=1/e;V=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));q=V@((A*w[:,None]).T@(tt*w));d=tt-A@q
    for i,l in enumerate(L):print('sector %d turn %d: %.5f +- %.5f depth %.4f +- %.4f readings %d, off the clock %+.2f +- %.2f min'%(l[0],l[1],tt[i],e[i],p[2+2*i],E[2+2*i],(abs(l[2])<.08).sum(),d[i]*1440,e[i]*1440))
    print('clock %.5f +- %.5f + N x %.6f +- %.6f, misfit %.1f for %d'%(q[0],V[0,0]**.5,q[1],V[1,1]**.5,((d*w)**2).sum(),m-2))
    i=[k for k,l in enumerate(L) if l[0]==96]
    if len(i)==2:print('gap between the two eclipses in sector 96: %.5f +- %.5f d'%(tt[i[1]]-tt[i[0]],np.hypot(*e[i])))
    # anything else: 2-hour bins
    Z=[]
    for s,t,f in C:
        x=((t-T0)/P+.5)%1-.5
        for a in np.arange(t[0],t[-1],1/12):
            k=(t>=a)&(t<a+1/12);b=((t>=a-.5)&(t<a-1/24))|((t>a+1/8)&(t<a+.5+1/12))
            if k.sum()<3 or b.sum()<10:continue
            Z.append((s,a,np.median(x[k]),1-np.median(f[k])/np.median(f[b])))
    Z=np.array(Z);o=abs(Z[:,2])>.006;print('two-hour bins away from the eclipse',o.sum(),'scatter %.5f'%(1.48*np.median(abs(Z[o,3]))),'five deepest (sector, day, turn, depth):',[tuple(np.round(z,4)) for z in Z[o][np.argsort(-Z[o][:,3])[:5]]])
    near=(abs(abs(Z[:,2])-.4982)<.02)|(abs(Z[:,2])>.48);print('bins near the second line-up (turn 0.48-0.52)',near.sum(),'sectors',sorted(set(Z[near,0])),'mean depth %.5f +- %.5f deepest %.5f'%(Z[near,3].mean(),Z[near,3].std()/near.sum()**.5,Z[near,3].max()))
    # apertures
    from astropy.wcs import WCS
    for s in(2,29,69,96,107):
        h=fits.open(glob.glob(f'd/t/tic/{s}/*.fits')[0]);F=np.array(h[1].data['FLUX'],float);t=np.array(h[1].data['TIME'],float);I=np.nanmedian(F,0);x,y=WCS(h[2].header).all_world2pix(354.3324378,-31.9509602,0);yy,xx=np.mgrid[:9,:9];R=np.hypot(xx-x,yy-y);b=np.nanmedian(F[:,I<np.nanpercentile(I,25)],1);ph=((t-T0)/P+.5)%1-.5;i=(abs(ph)*P<.025);u=(abs(ph)*P>.1)&(abs(ph)*P<.4);o=[]
        for rr in(.8,1.3,1.9,2.6):m=R<rr;f=F[:,m].sum(1)-b*m.sum();o.append('%.4f'%(1-np.nanmedian(f[i])/np.nanmedian(f[u])))
        print('sector',s,'depth in circles of 0.8 1.3 1.9 2.6 pixels',*o)
    np.savez('ecl.npz',q=q,**{f'p{k}':np.c_[l[2]+T0+l[1]*P-(q[0]+l[1]*q[1]),l[3]/np.polyval(np.polyfit(l[2][abs(l[2])>.1],l[3][abs(l[2])>.1],1),l[2]),np.full(len(l[2]),l[4])] for k,l in enumerate(L) if l[0]>56})
