"""Which templates, and is there a third set of lines? C sits at the system speed and moves against the pair on the 1162-day orbit."""
from tri import *
if __name__=='__main__':
    x=X0.copy();x[:9]=[-1,.026,.25,937.83,105.1,104.4,32.4,7,10]
    J=[];L=[]
    for n in('F2','F3','F4','F6','F5'):
        for b in(25,35):
            try:J.append((x,[tpl(n,b)]*2,None,(8,)));L.append((n,b))
            except Exception as e:print(n,'missing');break
    with Pool(9) as p:
        R=p.map(go,J,chunksize=1)
        for l,r in zip(L,R):print(l,round(r[0],1),np.round(r[1][:9],2),np.round(solve(vel(r[1])[:2],J[L.index(l)][1])[1],3))
        k=int(np.argmin([r[0] for r in R]));x=R[k][1];T=J[k][1];c0=R[k][0];print('best',L[k])
        J=[];L=[]
        for n in('F5','F9','G2','G8','K3'):
            for b in(5,20,60):
                y=x.copy();y[8]=8.;J.append((y,T+[tpl(n,b)],None,()));L.append((n,b))
        R=p.map(go,J,chunksize=1)
        for l,r,j in zip(L,R,J):
            a=solve(vel(r[1]),j[1],True);print('third star',l,'gain %.1f'%(c0-r[0]),'strengths',np.round(a[1],3),'+-',np.round(a[2][2]*SC**.5,3),np.round(r[1],3))
