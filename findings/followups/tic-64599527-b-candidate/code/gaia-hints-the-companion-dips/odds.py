"""New sectors, one clock for all sectors, the mean dip, and the odds from the two Gaia passes: dips on B against dips on A."""
import pickle,csv,numpy as np
from gaiab import R as RG,X as XG
import gaiab
from depth import P,T0,dep,shape
S=pickle.load(open('stack.pkl','rb'));Q={7:173,33:152,34:151,87:114,88:132,109:131,110:138,111:151}
# clock: shift of every sector
c=np.arange(-.5,.501,.01);L=[]
for s,X,dt in S:
    k=(Q[s]/1e6/dep(X,dt)[1])**2;e=np.array([X[:,3].mean()]);z=np.array([dep(X,dt,x)[0]/dep(X,dt,x)[1] for x in c]);l=.5*np.where(z>0,z*z,0)/k;p=np.exp(l-l.max());p/=p.sum();m=(c*p).sum();sd=np.sqrt(((c-m)**2*p).sum());L.append((e[0],m,sd,dep(X,dt)[0]*1e6,Q[s]));print('sector %3d turn %5.0f shift %+.3f +- %.3f h, depth %4.0f +- %3.0f ppm'%(s,e[0],m,sd,*L[-1][3:]))
L=np.array(L);w=1/L[:,2]**2;A=np.c_[np.ones(len(L)),L[:,0]]*w[:,None]**.5;C=np.linalg.inv(A.T@A);p=C@(A.T@(L[:,1]*w**.5));print('new clock: T0 shift %+.4f h, period %+.2e d +- %.1e; chi2 %.1f for 6'%(p[0],p[1]/24,C[1,1]**.5/24,(((L[:,1]-p[0]-p[1]*L[:,0])**2)*w).sum()))
W=1/L[:,4]**2;m=(W*L[:,3]).sum()/W.sum();print('mean depth %.0f +- %.0f ppm, chi2 for one depth %.1f for 7; sectors 110 and 111 together %.0f +- %.0f'%(m,W.sum()**-.5,(W*(L[:,3]-m)**2).sum(),(W*L[:,3])[6:].sum()/W[6:].sum(),W[6:].sum()**-.5))
E_=[];
for t,hh in((2457394.2882,None),(2458861.6276,None)):
    E=round((t-2457000-T0)/P);h=(t-2457000-T0-E*P)*24-p[0]-p[1]*E;e=np.sqrt(C[0,0]+2*E*C[0,1]+E*E*C[1,1]);E_.append((h,e));print('Gaia pass at BTJD %.3f: %.3f +- %.3f h from mid-dip'%(t-2457000,h,e))
# mean dip, both halves folded, 0.1 h steps (200-s sectors only)
X=np.concatenate([np.c_[x[:,0]-p[0]-p[1]*x[:,3],x[:,1:3]] for s,x,dt in S if s>=87]);ah=abs(X[:,0]);B=[]
for a in np.arange(0,1.2,.1):g=(ah>=a)&(ah<a+.1);w=1/X[g,2]**2;B.append((a+.05,1e6*(w*X[g,1]).sum()/w.sum(),1.15e6*w.sum()**-.5))
print('mean dip by distance from the middle [h: ppm]:',' '.join('%.2f:%.0f+-%.0f'%b for b in B))
SH=[]
X=np.concatenate([np.c_[x[:,0]-p[0]-p[1]*x[:,3],x[:,1:3],np.full(len(x),s)] for s,x,dt in S if s>=87]);w=1/X[:,2]**2
for T in np.arange(.6,1.61,.05):
    for f in(0.,.5,.8):
        q=lambda h:np.clip((T/2-abs(h))/(T/2*(1-f)),0,1);u=np.mean([q(X[:,0]+v) for v in(-.028,0,.028)],0);v=1/(w*u*u).sum();d=-v*(w*u*X[:,1]).sum();SH.append((d*d/v/1.3,T,f,d))
SH=np.array(SH);pr=np.exp(.5*(SH[:,0]-SH[:,0].max()));pr/=pr.sum();fr=.0254/1.0254;rng=np.random.default_rng(0);J=rng.choice(len(SH),4000,p=pr)
def expect(h,e):hh=h+rng.normal(0,e,len(J));return SH[J,3]*np.clip((SH[J,1]/2-abs(hh))/(SH[J,1]/2*(1-SH[J,2])),0,1)/fr
D=[expect(*x) for x in E_];print('if on B, Gaia should see B fainter by: %.2f%% (%.2f-%.2f) and %.2f%% (%.2f-%.2f)'%tuple(v for d in D for v in np.percentile(d,[50,16,84])*100))
XG=XG.copy();dip=np.array([np.argmin(abs(XG[:,0]-t)) for t in(2457394.29,2458861.63)]);isd=np.zeros(len(XG),bool);isd[dip]=1;isd|=abs(XG[:,4])<.46
def run(w,tel,fold,far):
    r=np.full(len(XG),np.nan)
    for i in range(len(XG)):
        d=abs((XG[:,1]-XG[i,1]+180)%360-180)
        if fold:d=np.minimum(d,abs((-XG[:,1]-XG[i,1]+180)%360-180))
        k=np.exp(-.5*(d/w)**2)*~isd
        if tel:k=k*(XG[:,5]==XG[i,5])
        k[i]=0
        if far:k=k*(abs(XG[:,0]-XG[i,0])>3)
        if k.sum()>=1:r[i]=np.average(XG[:,2],weights=k)*-1+XG[i,2]
    return r
for lab,a in(('near angle 5',(5,0,0,0)),('near angle 8',(8,0,0,0)),('near angle 12',(12,0,0,0)),('same telescope 8',(8,1,0,0)),('same telescope 12',(12,1,0,0)),('both sides of the line 5',(5,0,1,0)),('not within 3 days 8',(8,0,0,1))):
    r=run(*a);o=~isd&np.isfinite(r);s=r[o].std();lr=1.;lr1=[]
    for i,d in zip(dip,D):
        if not np.isfinite(r[i]):lr1.append(np.nan);continue
        t4=lambda x:(1+(x/s)**2/6/(4/6))**-3.5                    # noise with wide wings (t, 6)
        l=np.mean(t4(r[i]+d))/t4(r[i]);lr1.append(l);lr*=l
    print('%-26s scatter %.4f n %d | pass 1 %+.4f pass 2 %+.4f | odds for B: %s together %.1f | other passes as low as pass 1: %d'%(lab,s,o.sum(),r[dip[0]],r[dip[1]],np.round(lr1,1),lr,(r[o]<=r[dip[0]]).sum()))
# control: how often does another pass, out of dip, give odds this high when put in the place of pass 1?
print('control: every other clean pass put in the place of pass 1')
for lab,a in(('near angle 8',(8,0,0,0)),('same telescope 8',(8,1,0,0)),('not within 3 days 8',(8,0,0,1))):
    r=run(*a);o=np.where(~isd&np.isfinite(r))[0];s=r[o].std();t4=lambda x:(1+(x/s)**2/4)**-3.5
    od=np.array([np.mean(t4(r[i]+D[0]))/t4(r[i]) for i in o]);me=np.mean(t4(r[dip[0]]+D[0]))/t4(r[dip[0]])
    pl=np.array([np.mean(t4(r[i]-D[0][:400,None]+D[0][None,:400]),1)/t4(r[i]-D[0][:400]) for i in o]).ravel()
    print('%-22s odds of the real pass %.1f; %d of %d others reach it; with a dip of B planted the middle odds are %.1f, and %.0f%% give more than 3'%(lab,me,(od>=me).sum(),len(o),np.median(pl),100*(pl>3).mean()))
r=run(8,0,0,0);hh=XG[:,4].copy();hh[dip[0]]=E_[0][0];hh[dip[1]]=E_[1][0];g=np.isfinite(r)&(abs(hh)<12)
with open('c_pass.csv','w') as f:f.write('h,f\n'+''.join('%.3f,%.3f\n'%(hh[i],100*r[i]) for i in np.argsort(hh) if g[i] and i not in dip))
with open('c_dip.csv','w') as f:f.write('h,f\n'+''.join('%.3f,%.3f\n'%(hh[i],100*r[i]) for i in dip))
z=np.r_[-12:-1:1.,-1:1.001:.02,2:12.1:1];m=[-100*np.mean(SH[J,3]*np.clip((SH[J,1]/2-abs(x))/(SH[J,1]/2*(1-SH[J,2])),0,1)/fr) for x in z]
with open('c_exp.csv','w') as f:f.write('h,f\n'+''.join('%.3f,%.3f\n'%v for v in zip(z,m)))
print('chart: other passes within 12 h of a dip',g.sum()-2,'; lowest and highest [%%]: %.2f %.2f'%(100*r[g&~np.isin(np.arange(len(r)),dip)].min(),100*r[g&~np.isin(np.arange(len(r)),dip)].max()))
