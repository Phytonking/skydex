"""Third star dark: which periods, sizes and masses are allowed (made-up copies of the data), and controls with wrong eclipse times."""
from long import *
def mass(a,P,M):
    m=.2
    for _ in range(100):m=(a**3/(P/365.25)**2*(M+m)**2)**(1/3)
    return m
PS=(1800,2100,2400,2700,3000,3400,3900,4500,5300,6500)
def fitall(y,yt,n=3):
    o=None
    for P in PS:
        st=sorted([s for s in starts(P)],key=lambda s:parts(s[:6]+[1.],P,y,yt))[:n];r=solve(P,1,st,y,yt,900);
        if o is None or r.fun<o[0]:o=(r.fun,P,r.x)
    return o
def job(a):
    kind,k=a;g=np.random.default_rng(k)
    if kind=='redraw':
        b=min((r for r in pickle.load(open('long.pkl','rb')) if r[1]),key=lambda r:r[2]);P=b[0];q=b[6:];c1,c2,z,r,rt,d,u=parts(q,P,full=True);y=G.y-r+g.normal(size=len(r))*np.hypot(G.e,SG);yt=L[:,1]-rt*L[:,2]+g.normal(size=len(L))*L[:,2]*1.1
    else:
        y=G.y
        if kind=='flip':yt=-L[:,1]
        else:
            u=(L[:,0]-2700)/1000;s=g.normal()*2.2;c=g.normal()*2.2;yt=s*(u*u-u.var())+c*u**3+g.normal(size=len(L))*L[:,2]
    o=fitall(y,yt);return kind,o[0],o[1],*o[2]
if __name__=='__main__':
    J=[('redraw',k) for k in range(36)]+[('flip',0)]+[('bend',k) for k in range(45)]
    with Pool(6) as p:R=list(p.imap(job,J,1))
    pickle.dump(R,open('draw.pkl','wb'))
    A=np.array([[r[1],r[2],r[3],r[8],np.degrees(np.arccos(r[6]))] for r in R if r[0]=='redraw']);q=lambda v:np.round(np.percentile(v,[5,50,95]),3);print('redraws (5, 50, 95%%): P %s e %s a %s i %s'%tuple(map(q,(A[:,1],A[:,2],A[:,3],A[:,4]))))
    for M in(1.5,1.8,2.1):print('  pair %.1f suns: third %s suns'%(M,q([mass(a,P,M) for a,P in A[:,[3,1]]])))
    for r in R:
        if r[0]=='flip':print('eclipse times turned upside down: best total %.1f at %d d (true 92)'%(r[1],r[2]))
    b=np.array([r[1] for r in R if r[0]=='bend']);print('random bends of the clock: as good as the true one in %d of %d; best %.0f median %.0f'%((b<=92.5).sum(),len(b),b.min(),np.median(b)))
    for r in pickle.load(open('long.pkl','rb')):
        if r[1]:print('  P %d total %.1f: a %.3f third star %.3f suns (pair 1.8)'%(r[0],r[2],r[11],mass(r[11],r[0],1.8)))
