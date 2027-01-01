"""Limit on the lines of the pair: strengths with errors at plausible swings, both stars together; and planted stars."""
import faint
from faint import *
SC=.7387
def fake(s,f):
    rng=np.random.default_rng(s);N=[];V=[vC(),vF(95.),vF(-105.)];T=[tpl('F5',12),tpl('K3',25),tpl('K3',25)]
    for j,(lw,W,Q,q) in enumerate(D):u=sum(k*np.interp(lw-v[j]/C,*z) for k,v,z in zip((1-2*f,f,f),V,T))*W+rng.normal(size=len(lw))*SC**.5;N.append((lw,W,Q,u-Q@(Q.T@u)))
    return N
def job(a):
    k,x=a;F=Free(D if k=='real' else fake(*x),vC());n=x if k=='real' else 'K3';T=[tpl(n,25)]*2;o=[]
    for KA in range(70,131,10):
        for KB in range(70,131,10):g,s,cv=F.vecs([vF(KA),vF(-KB)],T);o.append((g/SC,KA,KB,s[0],s[1],(cv[0,0]*SC)**.5,(cv[1,1]*SC)**.5,s.sum(),(cv.sum()*SC)**.5))
    return k,x,max(o),o
if __name__=='__main__':
    with Pool(9) as p:R=p.map(job,[('real',n) for n in('F9','G8','K3')]+[('fake',(s,f)) for f in(0.,.01,.02,.04,.07) for s in range(6)],chunksize=1)
    for k,x,b,o in R:
        if k=='real':
            z=np.array(o);print(x,'best',np.round(b,4),'| sum of both: over all swings from %.4f to %.4f, error %.4f, highest 3-sigma limit %.4f'%(z[:,7].min(),z[:,7].max(),np.median(z[:,8]),(z[:,7]+3*z[:,8]).max()))
    for f in(0.,.01,.02,.04,.07):print('planted 2 x %.2f'%f,'gains',[round(b[0],1) for k,x,b,o in R if k=='fake' and x[1]==f],'sum',[round(b[7],3) for k,x,b,o in R if k=='fake' and x[1]==f])
