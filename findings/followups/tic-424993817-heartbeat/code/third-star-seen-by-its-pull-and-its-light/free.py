"""Third star without template stars for the pair: A and B share one completely free spectrum (B weaker by a free factor r); the third star is a real template at a chosen speed. Includes made-up spectra (made from other templates) with and without a third star."""
import numpy as np,sys
from tri import *
from scipy.linalg import cho_factor,cho_solve
LG=np.arange(np.log(8478.),np.log(8692.),9/C);NG=len(LG)
def rows(lw,v):
    x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.clip(np.floor(x).astype(int),0,NG-2);f=np.clip(x-i,0,1);return i,f
class Free:
    def __init__(s,D,V,r,sm=30.,sel=None):
        M=np.zeros((NG,NG));b=np.zeros(NG);s.P=[];yy=0
        for j in (range(len(D)) if sel is None else sel):
            lw,W,Q,q=D[j];X=np.zeros((len(lw),NG));k=np.arange(len(lw))
            for v,a in((V[0][j],1.),(V[1][j],r)):i,f=rows(lw,v);X[k,i]+=a*(1-f);X[k,i+1]+=a*f
            X*=W[:,None];X-=Q@(Q.T@X);M+=X.T@X;b+=X.T@q;yy+=q@q;s.P.append((j,X,Q,W,q,lw))
        d2=np.diff(np.eye(NG),2,axis=0);M+=sm*20*d2.T@d2+np.eye(NG);s.L=cho_factor(M);s.b=b;s.a=cho_solve(s.L,b);s.c0=yy-b@s.a
    def add(s,v,T):
        c=np.zeros(NG);uu=uy=0
        for j,X,Q,W,q,lw in s.P:
            u=np.interp(lw-v[j]/C,*T)*W;u=u-Q@(Q.T@u);c+=X.T@u;uu+=u@u;uy+=u@q
        h=cho_solve(s.L,c);n=uy-h@s.b;d=uu-c@h;return n/d,np.sqrt(SC/d),n*n/d/SC
R0=.94
def job(a):
    kind,arg=a;x=np.load('final.npy');V=vel(x)
    if kind=='scan':
        r,sel=arg;F=Free(D,V,r,sel=sel);tot=-F.a.min()/1;return a,F.c0/SC,[[(n,b,d,*F.add(V[2]+d,tpl(n,b))) for d in np.arange(-240,241,12.)] for n,b in(('F9',8),('G8',8),('K3',8),('G8',30))]
    if kind=='k3':
        F=Free(D,V,R0);o=outer(x,t);return a,0,[(k,*F.add(x[6]-k*o,tpl('G8',8))) for k in np.arange(-40,81,10.)]
    if kind=='kin':
        F=Free(D,vel(arg),R0);return a,F.c0/SC,[F.add(vel(arg)[2],tpl('G8',8))]
    s,f3,tn=arg;rng=np.random.default_rng(900+s);N=[];Tr=[tpl(tn,25),tpl(tn,25),tpl('F9',5)];st=[.455,.43,f3]
    for j,(lw,W,Q,q) in enumerate(D):
        u=sum(k*np.interp(lw-v[j]/C,*t_) for k,v,t_ in zip(st,V,Tr))*W+rng.normal(size=len(lw))*SC**.5;N.append((lw,W,Q,u-Q@(Q.T@u)))
    F=Free(N,V,R0);return a,F.c0/SC,[F.add(V[2],tpl('G8',8))]
if __name__=='__main__':
    n=np.arange(len(D));J=[('scan',(r,None)) for r in(.85,.94,1.)]+[('scan',(.94,n[n%2==0])),('scan',(.94,n[n%2==1])),('k3',None)]
    x=np.load('final.npy')
    for d in((4,2.),(4,-2.),(5,2.),(5,-2.),(1,.01),(2,.01),(3,.01)):y=x.copy();y[d[0]]+=d[1];J.append(('kin',y))
    J+=[('fake',(s,f,tn)) for s,(f,tn) in enumerate([(0.,'F4')]*6+[(0.,'F6')]*6+[(0.,'F3')]*6+[(.04,'F4')]*6)]
    with Pool(5 if len(sys.argv)<2 else 9) as p:R=p.map(job,J,chunksize=1)
    for (k,arg),c,o in R:
        if k=='scan':
            print('B/A',arg[0],'all' if arg[1] is None else 'half','chi2 %.1f'%c)
            for q in o:b=q[20];print('  ',b[0],b[1],'at system speed: share %.3f+-%.3f gain %.1f | other speeds:'%b[3:],' '.join('%d:%.0f%s'%(z[2],z[5],'-' if z[3]<0 else '') for z in q))
        elif k=='k3':print('K3 scan',' '.join('%d:%.1f'%(z[0],z[3]) for z in o))
        elif k=='kin':print('orbit changed slightly: chi2 %.1f third %.3f gain %.1f'%(c,o[0][0],o[0][2]))
    for l in((0.,'F4'),(0.,'F6'),(0.,'F3'),(.04,'F4')):z=np.array([o[0] for (k,a_),c,o in R if k=='fake' and a_[1:]==l]);print('made-up',l,'share',np.round(z[:,0],3).tolist(),'gain',np.round(z[:,2],1).tolist())
