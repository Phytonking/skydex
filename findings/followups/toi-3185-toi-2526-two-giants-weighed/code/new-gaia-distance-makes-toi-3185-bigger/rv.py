"""Speeds of both stars: three sets, a free level for each run, colours, copies of the period, shuffles, stretched orbit, steady drift, links with the line shape"""
import csv,numpy as np
from scipy.stats import spearmanr
from cfg import C as Q,S as NS
R=[r for r in csv.DictReader(open('entry/spectra.csv')) if r['usable']=='1' and r['tic']==Q['tic']]; O=list(csv.DictReader(open(f'own{NS}.csv'))); o=lambda k:np.array([float(r[k]) for r in O]); g=lambda k:np.array([float(r[k]) for r in R]); t=g('bjd_tdb')-2457000; J=np.geomspace(.3,60,50); T0,P=Q['T0'],Q['P']
run=np.r_[0,np.cumsum(np.diff(t)>300)]; LEV=np.array([(run==i).astype(float) for i in range(run.max()+1)]).T; one=np.ones((len(t),1))
def fit(y,e,X):
    W=1/(e**2+J[:,None]**2); A=np.einsum('jn,na,nb->jab',W,X,X); z=np.linalg.solve(A,np.einsum('jn,na,n->ja',W,X,y)[...,None])[...,0]; r=y-z@X.T; L=-.5*(r*r*W).sum(1)+.5*np.log(W).sum(1); i=L.argmax(); return L[i],J[i],z[i],np.sqrt(np.diag(np.linalg.inv(A[i])))
sn=lambda p:-np.sin(2*np.pi*(t-T0)/p); cs=lambda p:np.cos(2*np.pi*(t-T0)/p)
def kep(h,k):
    ec=np.hypot(h,k); w=np.arctan2(k,h); nu=np.pi/2-w; E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2)); M=2*np.pi*(t-T0)/P+E-ec*np.sin(E); E=M.copy()
    for _ in range(30): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return np.cos(2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))+w)+ec*np.cos(w)
if __name__=='__main__':
    print(NS,'runs:',[int((run==i).sum()) for i in range(run.max()+1)],'hours of the day span %.1f h'%(np.ptp((t%1)*24)))
    Y=[('entry speeds',g('velocity_km_s')*1e3,g('error')*1e3),('entry line list',(g('line_list_velocity_km_s')-np.median(g('line_list_velocity_km_s')))*1e3,g('line_list_error')*1e3),('own, all',o('v'),o('e')),('own, blue',o('blue'),o('eb')),('own, middle',o('mid'),o('em')),('own, red',o('red'),o('er'))]
    for n,y,e in Y:
        z=fit(y,e,one); a=fit(y,e,np.c_[one,sn(P)]); z2=fit(y,e,LEV); b=fit(y,e,np.c_[LEV,sn(P)]); d=fit(y,e,np.c_[LEV,sn(P),cs(P)]); m=LEV.shape[1]; print('%-16s one level K %.1f +- %.1f (extra %.1f, gain %.1f) | level per run K %.1f +- %.1f (extra %.1f, gain %.1f, levels %s) | free phase off by %.3f +- %.3f d'%(n,a[2][1],a[3][1],a[1],a[0]-z[0],b[2][m],b[3][m],b[1],b[0]-z2[0],' '.join('%.0f'%x for x in b[2][:m]),np.arctan2(-d[2][m+1],d[2][m])*P/2/np.pi,d[3][m+1]/np.hypot(*d[2][m:])*P/2/np.pi))
    al=[1/abs(k+s/P) for k in (1.0027379,1.) for s in (1,-1)]
    for n,y,e in (Y[0],Y[2]):
        z=fit(y,e,LEV)[0]; print(n,'gains: real period %.1f; twice %.1f; half %.1f; one-day copies (phase free):'%(fit(y,e,np.c_[LEV,sn(P),cs(P)])[0]-z,fit(y,e,np.c_[LEV,sn(2*P),cs(2*P)])[0]-z,fit(y,e,np.c_[LEV,sn(P/2),cs(P/2)])[0]-z),' '.join('%.4f d %.1f'%(p,fit(y,e,np.c_[LEV,sn(p),cs(p)])[0]-z) for p in al))
        f=np.arange(1/40,1.3,1/(6*min(np.ptp(t),1100))); A=np.array([fit(y,e,np.c_[LEV,sn(1/x),cs(1/x)])[0]-z for x in f]); s=[]
        for i in np.argsort(A)[::-1]:
            if all(abs(f[i]-x)>.006 for x,_ in s): s.append((f[i],A[i]))
            if len(s)==5: break
        print('   best periods:',' '.join('%.4f d (+%.1f)'%(1/x,a) for x,a in s))
    y,e=Y[0][1:]; z=fit(y,e,one)[0]; G=fit(y,e,np.c_[one,sn(P)])[0]-z; r=np.random.default_rng(1); q=np.array([(lambda u:fit(y[u],e[u],np.c_[one,sn(P)])[0]-z)(r.permutation(len(y))) for _ in range(4000)]); print('entry speeds shuffled: as good %d of 4000, best %.1f, real %.1f'%((q>=G).sum(),q.max(),G))
    gr=np.linspace(-.6,.6,49); H=[(h+1e-6,k+1e-6) for h in gr for k in gr if np.hypot(h,k)<.6]; KK=[kep(*h) for h in H]
    for n,y,e in (Y[0],Y[1],Y[2]): L=np.array([fit(y,e,np.c_[LEV,q_])[0] for q_ in KK]); ec=np.array([np.hypot(*h) for h in H]); w=np.exp(L-L.max())/np.maximum(ec,.02); i=np.argsort(ec); c=np.cumsum(w[i])/w.sum(); print('stretched orbit,',n,'best e %.2f gain %.1f, below %.2f (95%%)'%(ec[L.argmax()],L.max()-fit(y,e,np.c_[LEV,sn(P)])[0],ec[i][np.searchsorted(c,.95)]))
    y,e=Y[0][1:]; X=np.c_[one,sn(P),(t-t.mean())/365.25]; a=fit(y,e,X); print('drift %.1f +- %.1f m/s per year'%(a[2][2],a[3][2])); res=y-np.c_[LEV,sn(P)]@fit(y,e,np.c_[LEV,sn(P)])[2]; u=t>0
    for n,k in (('line lean','bisector'),('line width','line_width')): x=g(k); a,b=spearmanr(x[run>=run.max()-1 if NS=='3185' else u],y[run>=run.max()-1 if NS=='3185' else u]),spearmanr(x,res); print(n,'with speed r %.2f p %.2f; planet out r %.2f p %.2f'%(*a,*b))
    w=csv.writer(open(f'p_rv{NS}.csv','w'),lineterminator='\n'); w.writerow(['place','speed','err']); b=fit(y,e,np.c_[LEV,sn(P)])[2]; yy=y-LEV@b[:-1]
    for a,c,d in sorted(zip(((t-T0)/P+.5)%1-.5,yy,e)): w.writerow(['%.4f'%a,'%.1f'%c,'%.1f'%d])
