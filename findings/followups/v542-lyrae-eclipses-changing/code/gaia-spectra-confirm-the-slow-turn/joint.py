"""Both stars of V542 Lyrae fitted together: K1, K2, companion's mean speed, axis, ovalness and phase free; bright star's spectrum free. Axis held at each published rate's place. Redrawn dates."""
from both import *
def chi(x,t,D,T,wt=None,sm=3e5,ridge=3.,full=False):
    K1,K2,g,h,k,ph=x;q=p0.copy();q[1]+=ph;q[2],q[3],q[4],q[5]=h,k,1,0;S=-rv(q,t,1.67);wt=np.ones(len(t)) if wt is None else wt;M=REG*sm+np.eye(NG)*ridge;b=np.zeros(NG);r=np.zeros(NG);yy=A=Y=0.
    for j,(lw,W,Q,qq) in enumerate(D):
        if wt[j]==0:continue
        n=np.arange(len(lw));i,f=rows(lw,-K1*S[j]);X=csr_matrix((np.r_[(1-f)*W,f*W],(np.r_[n,n],np.r_[i,i+1])),shape=(len(lw),NG));U=X.T@Q;G=(X.T@X).tocoo();M[G.row,G.col]+=wt[j]*G.data;M-=wt[j]*U@U.T;b+=wt[j]*(X.T@qq);yy+=wt[j]*(qq@qq);u=np.interp(lw-(g+K2*S[j])/C,*T)*W;u=u-Q@(Q.T@u);A+=wt[j]*(u@u);Y+=wt[j]*(u@qq);r+=wt[j]*(X.T@u)
    L=cho_factor(M,overwrite_a=True,check_finite=False);z=cho_solve(L,b);f=cho_solve(L,r);A-=r@f;Y-=b@f;c=yy-b@z-Y*Y/A;return (c,Y/A) if full else c
def run(a):
    n,br,w,seed=a;T=tpl(n,br);wt=None
    if seed is not None:wt=np.bincount(np.random.default_rng(seed).integers(len(t),size=len(t)),minlength=len(t)).astype(float)
    if w is None:x=[67.,197.,-26.,p0[2],p0[3],0.];d=[4,6,5,.02,.03,.01];F=lambda x:x
    else:x=[67.,197.,-26.,.16,0.];d=[4,6,5,.02,.01];F=lambda x:(x[0],x[1],x[2],x[3]*np.cos(np.radians(w)),x[3]*np.sin(np.radians(w)),x[4])
    f=lambda x:chi(F(x),t,D,T,wt)/100;S=np.array([x]+[[q+(e if i==j else 0) for i,q in enumerate(x)] for j,e in enumerate(d)]);r=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=S,xatol=2e-3,fatol=2e-3,maxiter=260));X=np.array(F(r.x));return a,X,r.fun*100,chi(X,t,D,T,wt,full=True)[1]
def say(x):e=np.hypot(x[3],x[4]);w=np.degrees(np.arctan2(x[4],x[3]))%360;return 'K1 %.1f K2 %.1f mean %.1f e %.3f axis %.1f phase %+.4f d masses %.2f %.2f'%(x[0],x[1],x[2],e,w,x[5],*masses(x[0],x[1],e))
if __name__=='__main__':
    import sys
    J=[('F2',20,None,None),('F5',20,None,None),('A9',20,None,None)]+[('F2',20,w,None) for w in(169.5,216.,92.5,163.,177.1)] if sys.argv[1]=='fit' else [('F2',20,None,i) for i in range(int(sys.argv[2]),int(sys.argv[3]))]
    with Pool(8) as P_:
        for a,x,c,s in P_.imap(run,J,1):print(*a,say(x),'share %.4f chi2 %.1f'%(s,c),flush=True)
