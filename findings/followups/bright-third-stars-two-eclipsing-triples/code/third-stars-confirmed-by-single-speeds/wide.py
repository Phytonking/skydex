"""TIC 259168350: wide orbit from Gaia's positions, Gaia's speeds and the published eclipse-timing orbit, apart and together; masses."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9);KM=4.740470
d=reduce_epochs(list(csv.DictReader(open('d/3_EPOCH_ASTROMETRY'))))
V=np.array([(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open('d/3_EPOCH_PARAMETERS_RVS_SINGLE')) if r['rv_validity_flag']=='true']).T
ETV=dict(P=(1322,14),as_=(243/215.032,4/215.032),e=(.34,.04),w=(182.,7.),T=((58814-57936.5)/365.25,28/365.25))   # arXiv:2604.04004; T as MJD, reference 2017.5
NA,NV=len(d['y']),V.shape[1]
def model(q,JA,JV,ia,iv,use):
    """q: lnP,e,T,w,O,cos i, a_light(mas), K3, a_pair sin i (au)"""
    lP,e,T,w,O,ci,a,K,ap=q;P=np.exp(lP);e=np.clip(e,0,.95);ci=np.clip(ci,-1,1);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O);r=[]
    if 'a' in use:
        E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);ra=(c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y;de=(c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y;Sg,Cg=np.sin(d['psi']),np.cos(d['psi']);o=a*(Sg*ra+Cg*de)
        W=1/np.hypot(d['s'],JA);A=np.array([Sg,Cg,Sg*d['t'],Cg*d['t'],d['f']]).T*W[:,None];y=(d['y']-o)*W;A,y=A[ia],y[ia];p=np.linalg.lstsq(A,y,rcond=None)[0];r.append(y-A@p);model.plx=p[4]
    if 'v' in use:
        E=kepler(2*np.pi*((V[0]-T)/P%1),e);n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));m=K*(np.cos(n+w)+e*c);ww=1/np.hypot(V[2],JV);z=V[1]-m;g=np.sum((ww*ww*z)[iv])/np.sum((ww*ww)[iv]);r.append(((z-g)*ww)[iv])
    if 'e' in use:
        dT=(T-ETV['T'][0]+P/2)%P-P/2;dw=(np.degrees(w)-ETV['w'][0]+180)%360-180;r.append(np.array([(P*365.25-1322)/14,(e-.34)/.04,dw/7.,dT/ETV['T'][1],(ap-ETV['as_'][0])/ETV['as_'][1]]))
    return r
XS=[.01,.05,.1,.2,.2,.1,.1,.5,.02];LO=[-1,0,-9,-20,-20,-.9999,0,0,.5];HI=[3,.9,9,20,20,.9999,9,40,2]
def fit(a):
    q,JA,JV,ia,iv,use=a;r=least_squares(lambda z:np.concatenate(model(z,JA,JV,ia,iv,use)),q,x_scale=XS,bounds=(LO,HI),max_nfev=200);return 2*r.cost,r.x
def mass(q,plx,off=.053):
    P=np.exp(q[0]);e=q[1];si=np.sqrt(1-q[5]**2);a3s=q[7]/KM*P*np.sqrt(1-e*e)/(2*np.pi);aps=q[8];tot=((a3s+aps)/si)**3/P**2;al=q[6]/(plx+off);a3=a3s/si;L=(a3-al)/(a3+aps/si)   # light share of the pair
    return tot*aps/(a3s+aps),tot*a3s/(a3s+aps),np.degrees(np.arccos(abs(q[5]))),a3,al,L
if __name__=='__main__':
    rng=np.random.default_rng(1);al,av=np.arange(NA),np.arange(NV);print('positions',NA,'speeds',NV);JA,JV=.1,.5
    ST=[[np.log(3.55),.3,rng.uniform(-3,3),rng.uniform(0,6.28),rng.uniform(0,6.28),s*.8,2.1,9,1.13] for s in(1,-1) for _ in range(27)]
    with Pool(9) as p:
        for it in range(3):
            c,q=min(p.map(fit,[(s,JA,JV,al,av,'ave') for s in (ST if it==0 else [q])]),key=lambda r:r[0])
            for JA in np.geomspace(.003,1,120):
                if (model(q,JA,JV,al,av,'a')[0]**2).sum()<NA-10:break
            for JV in np.linspace(0,4,81):
                if (model(q,JA,JV,al,av,'v')[0]**2).sum()<NV-4:break
        print('extra noise %.3f mas %.2f km/s'%(JA,JV));nm='P e T w O cosi a K3 apsini'.split()
        for u in('a','v','av','ave'):
            c,x=min(p.map(fit,[(s,JA,JV,al,av,u) for s in [q]+ST[::6]]),key=lambda r:r[0]);print(u,'chi2 %.1f'%c,'P %.0f e %.3f w %.0f tilt %.1f a %.3f K3 %.2f'%(np.exp(x[0])*365.25,x[1],np.degrees(x[3])%360,np.degrees(np.arccos(abs(x[5]))),x[6],x[7]));
            if u=='ave':q=x
        model(q,JA,JV,al,av,'a');print('parallax',model.plx,'M3, pair, tilt, a3, a_light, L',np.round(mass(q,model.plx),3))
        J=[(q,JA,JV,np.sort(rng.integers(0,NA,NA)),np.sort(rng.integers(0,NV,NV)),'ave') for _ in range(180)];B=[]
        for j,(c,x) in zip(J,p.map(fit,J,chunksize=4)):model(x,JA,JV,j[3],j[4],'a');B.append(np.r_[mass(x,model.plx),x[7],model.plx])
        B=np.array(B);np.save('wide.npy',B)
        for l,z in zip('M3 Mpair tilt a3 a_light L K3 plx'.split(),B.T):print('redrawn',l,np.round(np.percentile(z,[2.5,16,50,84,97.5]),3))
        # force the pair to be dark: a_light = a3
        def tied(z):
            P=np.exp(z[0]);return np.r_[z[:6],z[6]/KM*P*np.sqrt(1-z[1]**2)/(2*np.pi)/np.sqrt(1-z[5]**2)*(1-LP*(1+z[7]/(z[6]/KM*P*np.sqrt(1-z[1]**2)/(2*np.pi))))*(PX+.053),z[6],z[7]]
        PX=model.plx if 0 else 1.33
        for LP in(0.,.02,.05,.1,.15):
            x=q
            for _ in range(3):
                f=min((least_squares(lambda z:np.concatenate(model(tied(z),JA,JV,al,av,'ave')),np.r_[x[:5],ci,x[7:]],x_scale=XS[:6]+XS[7:],bounds=(LO[:6]+LO[7:],HI[:6]+HI[7:])) for ci in(.6*np.sign(q[5]),.8*np.sign(q[5]))),key=lambda r:r.cost);x=tied(f.x);model(x,JA,JV,al,av,'a');PX=model.plx
            print('pair gives %.0f%%: chi2 %.1f'%(LP*100,2*f.cost),'plx %.3f'%PX,'M3 %.2f pair %.2f tilt %.1f'%mass(x,PX)[:3])
