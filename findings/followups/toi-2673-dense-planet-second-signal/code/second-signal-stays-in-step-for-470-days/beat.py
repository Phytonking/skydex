"""Does the 10.86-day signal keep size and beat? Two runs, and pieces of the first run; against made-up planets and wandering spots"""
import numpy as np,spd as S
t,v,e=S.t,S.v,S.e; g=S.season()
def piece(y,P,parts):
    # common inner planet, own offset and own 10.86-d wave per piece
    X=[S.cs(S.P1)]+[((parts==k)[:,None]*np.c_[np.ones(len(t)),S.cs(P)]) for k in range(parts.max()+1)]; X=np.concatenate(X,1); L,s,b=S.lnL(y,X); W=1/(e**2+s*s); C=np.linalg.inv((X*W[:,None]).T@X); o=[]
    for k in range(parts.max()+1): a,c=b[2+3*k+1:2+3*k+3]; K=np.hypot(a,c); o.append((K,np.degrees(np.arctan2(c,a))%360,np.sqrt(C[2+3*k+1,2+3*k+1]),np.degrees(np.sqrt(C[2+3*k+1,2+3*k+1])/K)))
    return L,s,o
if __name__=='__main__':
    for nm,y in (('speed',v),('line list',S.l)):
        for P in (10.850,10.863,1.0975):
            L,s,o=piece(y,P,g); X=np.c_[S.cs(S.P1),g==0,g==1,S.cs(P)].astype(float); L0=S.lnL(y,X)[0]; print(nm,P,'two runs:',' | '.join('K %.1f+-%.1f phase %.0f+-%.0f'%(a,c,b,d) for a,b,c,d in o),'own waves better by %.1f'%(L-L0))
        h=g.copy(); q=np.quantile(t[g==0],[.34,.67]); parts=np.where(g==1,3,np.digitize(t,q)); L,s,o=piece(y,10.858,parts); print('   four pieces',[int((parts==k).sum()) for k in range(4)],' | '.join('K %.1f+-%.1f phase %.0f+-%.0f'%(a,c,b,d) for a,b,c,d in o))
