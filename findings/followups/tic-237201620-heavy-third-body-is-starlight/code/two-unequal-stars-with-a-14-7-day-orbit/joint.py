"""In all files star A is the FAINTER star of the inner pair and B the brighter. Joint fit: inner orbit of A and B, wide swing K3 of their centre, and the eclipsing pair's two swings. Errors from resampled spectra; halves; other templates. chi2 is divided by SC because Gaia's listed errors are too large here (chi2 per pixel 0.75)."""
from fit import *
SC0=20910/27900.
S=np.array([.003,.05,.05,2,2,1.5,1.5,40,15.])
# x: P, e cos w, e sin w, mean-longitude date, KA, KB, K3, KC, KD ; g solved last
def vel(x,tt=None):
    P,a,b,L,KA,KB,K3,KC,KD,g=x;e=min(np.hypot(a,b),.9);w=np.arctan2(b,a)
    T=L-P*(0-0) if e<1e-9 else L+P*((w-np.pi/2)-0)/(2*np.pi)   # L = date at which mean longitude is 90 deg
    c=g+K3*wv;I=inner(t,P,e,w,T)-e*np.cos(w);s=np.sin(2*np.pi*ph);d=g-17.9*wv;return [c+KA*I,c-KB*I,d-KC*s,d+KD*s]
SS=np.append(S,1.5)
def prior(x):return ((x[7]-110)/50)**2+((x[8]-300)/40)**2   # loose, from the 10.6-h period and about 1.4-1.9 suns
def go(a):
    x0,T,sel=a;f=lambda z:solve(vel(x0+z*SS),T,sel=sel)[0]/SC0+prior(x0+z*SS)
    r=minimize(f,np.zeros(10),method='BFGS',options=dict(maxiter=80,gtol=.03));return r.fun,x0+r.x*SS,r.hess_inv
def mass(x):
    P,a,b,L,KA,KB,K3=x[:7];q=1.03615e-7*(1-a*a-b*b)**1.5*(KA+KB)**2*P;A,B=q*KB,q*KA;Q=1.03615e-7*(1-.246**2)**1.5*(K3+17.9)**2*1729;return A,B,Q*17.9,Q*K3,KA/KB
TT=lambda a='F9',b='F9',c='F7',ba=15,bb=15,bc=150,bd=90:[tpl(a,ba),tpl(b,bb),tpl(c,bc),tpl(c,bd)]
def start():
    p=np.load('ab.npy');P,e,w,T,KA,KB,g=p[:7]
    if KA>KB:KA,KB,w=KB,KA,w+np.pi
    e=abs(e);L=T-P*(w-np.pi/2)/(2*np.pi);L+=P*np.round((1000-L)/P);return np.array([P,e*np.cos(w),e*np.sin(w),L,KA,KB,10.5,120,300,g+KA*0])
if __name__=='__main__':
    n=len(t);T0=TT();r=min((go((start()+np.array([0,0,0,k,0,0,0,0,0,0]),T0,None)) for k in(0,7.3)),key=lambda r:r[0]);x=r[1];np.save('joint.npy',x)
    lab='P ecosw esinw L KA KB K3 KC KD g'.split();c,a,ea,per=solve(vel(x),T0,True)
    print('chi2 %.1f scaled %.1f'%(c,c/SC0));print(dict(zip(lab,np.round(x,4))),'e',round(float(np.hypot(*x[1:3])),3));print('strengths A B C D',np.round(a,3),np.round(ea*SC0**.5,3));print('MA sin3i, MB sin3i, M3, Mpair, MB/MA',np.round(mass(x),3))
    i=np.arange(n);rng=np.random.default_rng(2);J=[(x,T0,i[i%2==0]),(x,T0,i[i%2==1]),(x,T0,i[:n//2]),(x,T0,i[n//2:])]+[(x,TT(*q),None) for q in(('F7','F9'),('F7','G2'),('F9','G2'),('F9','G8'),('F5','F9'),('F9','F9','F9'),('F9','F9','F7',8,8),('F9','F9','F7',25,25),('F9','F9','G2'))]
    nj=len(J);J+=[(x,T0,np.sort(rng.integers(0,n,n))) for _ in range(90)]
    with Pool(9) as p:R=p.map(go,J,chunksize=1)
    for k,l in enumerate(['odd','even','first half','second half','F7+F9','F7+G2','F9+G2','F9+G8','F5+F9','pair F9','b 8','b 25','pair G2']):
        y=R[k][1];print(l,'chi2 %.1f'%R[k][0],np.round(y,3),'masses',np.round(mass(y),3),'strengths',np.round(solve(vel(y),J[k][1],sel=J[k][2])[1],3))
    B=np.array([r[1] for r in R[nj:]]);M=np.array([mass(b) for b in B]);A=np.array([solve(vel(b),T0,sel=j[2])[1] for b,j in zip(B,J[nj:])])
    q=lambda Z:np.round(np.percentile(Z,[16,50,84],axis=0).T,3).tolist()
    print('resampled');print(dict(zip(lab,q(B))));print('masses',q(M));print('strengths',q(A),'A/B',q(A[:,0]/A[:,1]),'share third',q(A[:,:2].sum(1)/A.sum(1)))
    np.save('boot.npy',np.c_[B,M,A])
