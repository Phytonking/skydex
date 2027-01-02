"""Third star from the eclipse times: period search. Each kind of eclipse has its own constant in every sector (apsidal motion, spots), only the common wander counts; then also with one constant per kind."""
import numpy as np,pickle
O=[o for o in pickle.load(open('clean.pkl','rb')) if o[1]==1.5]
Y=[]
for o in O:
    for j in(0,1):
        for x in o[4][j][2]:Y.append((o[0],j,x[0],x[1]))
Y=np.array(Y);S,J,t,y=Y.T
if __name__=='__main__':
    for s in np.unique(S):
        m=S==s;i=np.argsort(t[m]);print('sector %d'%s,' '.join('%.1f%s%+.1f'%(a,'ms'[int(b)],c) for a,b,c in zip(t[m][i],J[m][i],y[m][i]-np.array([y[m&(J==q)].mean() for q in J[m][i]]))))
G=1/np.arange(1/400,1/5,1/30000.)
def base(mode):
    if mode=='free':return np.array([(S==s)&(J==j) for s in np.unique(S) for j in(0,1)],float).T
    return np.c_[J==0,J==1,(t-2800)/1000]
def scan(y,mode,e=None,G=G):
    B=base(mode);q,_=np.linalg.qr(B);r=y-q@(q.T@y);o=np.empty(len(G))
    for i,p in enumerate(G):
        a=2*np.pi*t/p;X=np.c_[np.sin(a),np.cos(a)];X=X-q@(q.T@X);z=r-X@np.linalg.lstsq(X,r,rcond=None)[0];o[i]=z@z
    return r@r,o
if __name__=='__main__':
    for mode in('free','one'):
        c0,o=scan(y,mode);l=[]
        for i in np.argsort(o):
            if all(abs(1/G[i]-1/G[j])>1/2500 for j in l):l.append(i)
            if len(l)==12:break
        print(mode,'rest %.2f min rms'%(c0/len(y))**.5,'| best:','; '.join('%.2f d %.2f'%(G[i],(o[i]/len(y))**.5) for i in l))
