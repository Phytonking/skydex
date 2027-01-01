"""Length and steepness of the dip: all 67 dips fitted together; errors from drawing the dips again at random; star density they ask for."""
import csv,numpy as np
from multiprocessing import Pool
from lc import *
w=1.5;t,y,Q=load();W=windows(t,y,w=w);BB=np.arange(0,1.0,.06);LL=np.arange(8,19,.5);DT=np.arange(-.06,.061,.015)
def table(a):
    L,b=a;o=[]
    for dt in DT:
        for n,x,r,q,_ in W:m=-tr(x-dt,L/24,b);m=m-q@(q.T@m);o+=[m@r,m@m]
    return np.array(o).reshape(len(DT),len(W),2)
def boxes(d):return d
if __name__=='__main__':
    K=[(L,b) for L in LL for b in BB]
    with Pool(9) as p:A=np.array(p.map(table,K)).reshape(len(LL),len(BB),len(DT),len(W),2)
    rms=np.array([r.std() for _,_,r,_,_ in W]);z=np.concatenate([windows(t,y,w=w,off=o) for o in np.linspace(1.5,P0-1.5,40)],0) if 0 else None
    fk=np.array([amp(windows(t,y,w=w,off=o)) for o in np.linspace(1.5,P0-1.5,60)]);e0=1.4826*np.median(abs(fk-np.median(fk)));wt=np.median(rms)**2/rms**2
    den=sum(((-tr(x,13.4/24,.3)+q@(q.T@tr(x,13.4/24,.3)))**2).sum() for _,x,_,q,_ in W);sg=e0*den**.5   # noise per point that explains the scatter at other starts
    def best(c):
        N=(A[...,0]*c).sum(-1);D=(A[...,1]*c).sum(-1);return N**2/D/sg**2,N/D
    X,am=best(np.ones(len(W)));i=np.unravel_index(X.argmax(),X.shape);print('best: length %.1f h, track %.2f, clock off %.2f h, depth %.0f ppm, strength %.1f'%(LL[i[0]],BB[i[1]],DT[i[2]]*24,am[i],X.max()**.5))
    print('length (h): chi2 above the best ',' '.join('%.1f:%.1f'%(L,X.max()-X[j].max()) for j,L in enumerate(LL)));print('track: chi2 above the best ',' '.join('%.2f:%.1f'%(b,X.max()-X[:,j].max()) for j,b in enumerate(BB)))
    rng=np.random.default_rng(1);O=[]
    for _ in range(3000):
        c=np.bincount(rng.integers(0,len(W),len(W)),minlength=len(W));x,_=best(c);j=np.unravel_index(x.argmax(),x.shape);O.append((LL[j[0]],BB[j[1]],DT[j[2]]*24))
    O=np.array(O);print('dips drawn at random: length %.1f (%.1f to %.1f, 95%% %.1f to %.1f) h, track %.2f (%.2f to %.2f)'%(*np.percentile(O[:,0],[50,16,84,2.5,97.5]),*np.percentile(O[:,1],[50,16,84])))
    odd=np.array([x[0]%2 for x in W]);
    for nm,c in(('odd',odd),('even',1-odd),('first half',(np.arange(len(W))<len(W)//2)*1),('second half',(np.arange(len(W))>=len(W)//2)*1)):x,a=best(c);j=np.unravel_index(x.argmax(),x.shape);print('  %-11s length %.1f h, depth %.0f ppm, clock %.1f h'%(nm,LL[j[0]],a[j],DT[j[2]]*24))
    # folded light
    H=np.concatenate([x for _,x,_,_,_ in W])*24;F=[]
    for n,x,r,q,v in W:k=abs(x)>.34;B=np.vander(x/w,3);F.append(v-B@np.linalg.lstsq(B[k],v[k],rcond=None)[0])
    F=np.concatenate(F);wr=csv.writer(open('c_fold.csv','w'));wr.writerow(['hours','ppm']);bins=np.arange(-30,30,1.);[wr.writerow([round(a+.5,1),round(F[(H>=a)&(H<a+1)].mean(),1)]) for a in bins]
    g=np.linspace(-30,30,241);wr=csv.writer(open('c_fit.csv','w'));wr.writerow(['hours','ppm']);[wr.writerow([round(a,2),round(v,1)]) for a,v in zip(g,-am[i]*tr(g/24-DT[i[2]],LL[i[0]]/24,BB[i[1]]))]
    m=lambda a,b:(F[(H>=a)&(H<b)].mean(),F[(H>=a)&(H<b)].std()/((H>=a)&(H<b)).sum()**.5);print('light by hours from the middle:',[(a,round(m(a,a+2)[0]),round(m(a,a+2)[1])) for a in range(-16,16,2)])
