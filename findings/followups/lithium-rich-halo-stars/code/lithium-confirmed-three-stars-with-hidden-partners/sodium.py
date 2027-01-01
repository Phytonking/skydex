"""Stricter sodium test. (1) star's sodium and the gas between the stars are fitted together. (2) the sodium expected for each star comes from its own calcium, iron, magnesium and hydrogen lines, learned on the twins."""
import csv,os,numpy as np
from lines import C
R=[r for r in csv.DictReader(open('lines.csv'))];P={(r['li_star'],r['gaia']):r for r in csv.DictReader(open('pick.csv'))};S={r['gaia_dr3']:r for r in csv.DictReader(open('entry/stars.csv'))};O={r['gaia_dr3']:r for r in csv.DictReader(open('entry/sodium.csv'))}
D=[5891.58,5897.56]
def na(t,v,plant=0):
    w,f,q=np.load(f'd/sp/{t}.npy').astype(float);x=w/(1+v/C);k=(x>5874)&(x<5915)&(q>0);x,f,q=x[k],f[k],q[k];s=.86;g=lambda c:np.exp(-.5*((x-c)/s)**2);n=(2*np.pi)**.5*s*1000
    if plant:f=f*(1-plant/2/n*(g(D[0])+g(D[1])))
    gas=[c/(1+v/C) for c in D];A=np.c_[np.ones(len(x)),(x-5894)/20,((x-5894)/20)**2,-g(D[0]),-g(D[1]),-g(gas[0]),-g(gas[1])];core=sum(g(c) for c in D+gas)>.05;ok=np.ones(len(x),bool)
    for _ in range(3):
        W=np.sqrt(q*ok);p=np.linalg.lstsq(A*W[:,None],f*W,rcond=None)[0];r=(f-A@p)*np.sqrt(q);sd=max(1,1.4826*np.median(abs(r)));ok=core|(abs(r)<4*sd)
    Cv=np.linalg.pinv((A*W[:,None]).T@(A*W[:,None]));return (p[3]+p[4])*n/p[0],(Cv[3,3]+Cv[4,4]+2*Cv[3,4])**.5*n/p[0]*sd,(p[5]+p[6])*n/p[0]
if __name__=='__main__':
    T=[]
    for r in R:
        p=P[(r['li_star'],r['gaia'])];v=float(r['vrad'])
        if abs(v)<120 or abs(abs(v)-304)<45:continue       # gas must stand clear of both star lines
        if S[r['li_star']]['note'].startswith('unclear'):continue
        a=na(p['targetid'],v);b=na(p['targetid'],v,100);T.append([r['li_star'],r['gaia']==r['li_star'],*a,b[0]-a[0]]+[float(p[k]) for k in('teff','logg','feh','alphafe')]+[float(r[k]) for k in('Ca II','Fe I','Mg b','H alpha')])
    L=np.array([t[1] for t in T]);A=np.array([t[2:] for t in T]);gs=np.array([t[0] for t in T]);good=np.isfinite(A).all(1)&(A[:,1]<150);print('fast stars with gas clear of the lines: lithium',(L&good).sum(),'twins',(~L&good).sum(),'| planted 100 mA comes back as %.0f'%np.median(A[good,3]))
    def run(cols,nm,sub=None):
        k=good if sub is None else good&np.isin(gs,sub);c0=np.nanmedian(A[good][:,cols],0);X=(A[:,cols]-c0)/(1.4826*np.nanmedian(abs(A[good][:,cols]-c0),0));k=k&(abs(X)<5).all(1);X=np.c_[np.ones(len(A)),np.clip(X,-5,5)];X=np.c_[X,X[:,1:]**2];tw=k&~L;ok=tw.copy()
        for _ in range(3):b=np.linalg.lstsq(X[ok],A[ok,0],rcond=None)[0];r=A[:,0]-X@b;s=1.4826*np.median(abs(r[ok]-np.median(r[ok])));ok=tw&(abs(r)<4*s)
        d=r[k&L];rng=np.random.default_rng(1);nu=np.array([np.median(rng.choice(r[tw],len(d),replace=False)) for _ in range(20000)]);print(f'  {nm:46s} extra sodium {np.median(d):+.0f} +- {nu.std():.0f} mA, higher {(d>0).sum()}/{len(d)}, chance {np.mean(nu>=np.median(d)):.5f}, scatter of twins {s:.0f}');return r
    a=[i for i in S if O.get(i,{}).get('group')=='first'];b=[i for i in S if i not in a]
    for nm,c in(('catalogue numbers only (as the entry)',[4,5,6,7]),('temperature, gravity + calcium, iron, magnesium',[4,5,8,9,10]),('lines only, no catalogue',[8,9,10,11])):
        r=run(c,nm)
        if c==[4,5,8,9,10]:keep=r
        for n2,s2 in(('   entry first group',a),('   all others',b)):run(c,n2,s2)
    r=keep;k=np.flatnonzero(L&good);w=csv.writer(open('sodium_mine.csv','w'));w.writerow('gaia_dr3,sodium_mA,error_mA,gas_mA,extra_mA,lithium_mA,lithium_error'.split(','));li={r['gaia']:r for r in R if r['gaia']==r['li_star']}
    for j in k:w.writerow([gs[j],*np.round(A[j,:3],0),round(r[j]),li[gs[j]]['Li'],li[gs[j]]['Li_e']])
    x=np.array([float(li[gs[j]]['Li']) for j in k]);from scipy.stats import spearmanr;print('lithium against extra sodium: rank correlation %.2f chance %.2f'%spearmanr(x,r[k]));np.save('d/nares.npy',np.array([r[good&~L]]))
    q=[j for j in k];tw=good&~L;e=r[q];print('single stars, second method: above +150 mA: %d of %d (twins %.1f%%); between -150 and +90 mA: %d; below -150: %d'%((e>150).sum(),len(e),100*(r[tw]>150).mean(),((e<=90)&(e>-150)).sum(),(e<-150).sum()))
    sn={p['gaia']:float(p['sn_r']) for p in P.values()};o=sorted(q,key=lambda j:-sn[gs[j]]);print('sharpest spectra first:',[(gs[j],round(sn[gs[j]]),round(r[j])) for j in o[:8]])
    import csv as c_;w=c_.writer(open('c_twin.csv','w'));w.writerow(['li','na']);tl={(r['li_star'],r['gaia']):float(r['Li']) for r in R};ng=[(t[0],t[1]) for t in T]
    ki=[(r['li_star'],r['gaia']) for r in R if abs(float(r['vrad']))>=120 and abs(abs(float(r['vrad']))-304)>=45 and not S[r['li_star']]['note'].startswith('unclear')]
    w.writerows([[round(tl[ki[j]],1),round(keep[j])] for j in np.flatnonzero(tw) if np.isfinite(tl[ki[j]]) and abs(keep[j])<700 and abs(tl[ki[j]])<250])
