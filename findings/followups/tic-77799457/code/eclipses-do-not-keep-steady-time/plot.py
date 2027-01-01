import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): import drift as G
w=lambda n,a:np.savetxt(n,np.array(a),delimiter=',',header='x,y',comments='',fmt='%.3f')
yr=lambda t:2014.934+t/365.25
w('p_a.csv',[(yr(t),r*1440) for t,r,k in zip(G.t,G.r,G.k) if not k]); w('p_b.csv',[(yr(t),r*1440) for t,r,k in zip(G.t,G.r,G.k) if k])
N=np.linspace(-195,150,60); X=np.c_[~G.k,G.k,G.n,G.n.astype(float)**2].astype(float); c=np.linalg.lstsq(X/G.e[:,None],G.t/G.e,rcond=None)[0]; d=c[:3]-G.b; a=(d[0]+d[1])/2; w('p_bend.csv',[(yr(3077.2177+n*7.699712),(a+d[2]*n+c[3]*n*n)*1440) for n in N]); w('p_line.csv',[(yr(3077.2177+n*7.699712),0) for n in (-195,150)])
