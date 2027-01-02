import json,sys,math,numpy as np; sys.path[:0]=['lib','wob','hvy','tri']; import orbit as O; from f import mass,rvshape; from b import rows,rob,fit; from predict import rv,con; from scipy.optimize import least_squares; from concurrent.futures import ProcessPoolExecutor as X
Y={y['id']:y for y in json.load(open('tri/g.json'))}
def joint(d,s,R,e,st,free,sg):
    B=O.base(d,1); P,ec,T,c=st; x0=np.r_[math.log(P),min(max(ec,.02),.94),T,c,np.median(R[:,1]),1.]
    def res(x,full=False):
        P,ec,T=math.exp(x[0]),x[1],x[2]; TI=x[8:12]; r=(d['y']-B@x[3:8]-O.orbit_cols(d,P,ec,T)@TI)/s; a,inc=O.campbell(*TI); K=2*math.pi*(a/max(x[5],.5))/x[13]*math.sin(math.radians(inc))/P/math.sqrt(1-ec*ec)*4.74047*sg
        z=(R[:,1]-x[12]-K*rvshape(R[:,0],P,ec,T,TI))/e
        return (r,z,K,a,inc) if full else np.r_[r,z,0 if free else (x[13]-1)/1e-4]
    lo=np.full(14,-np.inf);hi=np.full(14,np.inf); lo[0],hi[0]=math.log(.02),math.log(80); lo[1],hi[1]=0,.97; lo[13],hi[13]=.1,2.; x0=np.clip(x0,lo+1e-9,hi-1e-9)
    try: w=least_squares(res,x0,bounds=(lo,hi),x_scale=np.r_[.01,.02,.02*P,np.full(5,.1),np.full(4,.1),.3,.05],loss='soft_l1',f_scale=3,max_nfev=300)
    except Exception: return None
    r,z,K,a,inc=res(w.x,True)
    try: C=np.linalg.inv(w.jac.T@w.jac)
    except Exception: C=np.full((14,14),np.nan)
    return dict(tot=2*w.cost,cr=float(np.sum(np.minimum(r*r,25))),cz=float(np.sum(np.minimum(z*z,25))),x=w.x.tolist(),C=C.tolist(),K=abs(K),a=a,inc=inc,sg=sg,P=math.exp(w.x[0]),e=float(w.x[1]),T=float(w.x[2]),plx=float(w.x[5]),q=float(w.x[13]),eP=float(math.exp(w.x[0])*math.sqrt(abs(C[0][0]))),eq=float(math.sqrt(abs(C[13][13]))))
def go(i):
    y=Y[i]; d=O.reduce_epochs(rows(i)); s=np.hypot(d['s'],y['fl']); R=rv(i); e=np.hypot(R[:,2],.3); S=[]
    for F in fit(d,s)[:6]:
        P=F[1]; T=F[3]*P; T-=P*round(T/P); S.append((P,F[2],T,np.array(F[4])))
    Pk=y['Pk']/365.25
    for ec in(.05,.3,.6):   # starts from the velocity period
        for ph in(0,.33,.67):
            M=np.hstack([O.base(d,1),O.orbit_cols(d,Pk,ec,ph*Pk)]); S.append((Pk,ec,ph*Pk,rob(M,d['y'],s)[0]))
    out=[]
    for st in S:
        for sg in(1,-1):
            r=joint(d,s,R,e,st,False,sg)
            if r: out.append(r)
    out.sort(key=lambda r:r['tot']); b=out[0]; alt=next((r['tot'] for r in out if abs(math.log(r['P']/b['P']))>.18),1e9); wr=min([r['tot'] for r in out if r['sg']!=b['sg'] and abs(math.log(r['P']/b['P']))<.18] or [1e9])
    f=min([r for r in [joint(d,s,R,e,(b['P'],b['e'],b['T'],np.r_[b['x'][3:8],b['x'][8:12]]),True,b['sg'])] if r] or [b],key=lambda r:r['tot'])
    c0=con(R[:,1],e)[0]; n=len(d['t']); m=len(R); dz=max(m-3,1); dr=max(n-12,1)
    return dict(y,nv=m,nvis=n,c0=c0,dark={k:v for k,v in b.items()},free=f,dalt=alt-b['tot'],dwrong=wr-b['tot'],m2d=mass(b['a'],b['P'],b['plx'],y['m']),m2f=mass(f['a']/f['q'],f['P'],f['plx'],y['m']),ok=bool(m>=10 and f['cz']/dz<2 and f['cr']/dr<2 and c0-f['cz']>30 and wr-b['tot']>30 and alt-b['tot']>15))
def safe(i):
    try: return go(i)
    except Exception as q: return dict(Y[i],ok=False,err=str(q)[:120])
if __name__=='__main__':
    I=sys.argv[1:] or [i for i,y in Y.items() if y['n']>20 and y['nrv']>=10 and y['Fz']>20]
    with X() as x: H=list(x.map(safe,I,chunksize=1))
    json.dump(H,open('tri/h.json','w')); print('tried',len(H),'errors',sum('err' in h for h in H),[h['err'] for h in H if 'err' in h][:2],'accepted',sum(h['ok'] for h in H))
    for h in sorted([h for h in H if h['ok']],key=lambda h:h['dark']['P']):
        b,f=h['dark'],h['free']; print(h['id'],f"{1000/h['p']:.0f}pc G{h['G']:.1f} m{h['m']:.2f} ov{h['over']:.1f} s{h['sep']:.1f} {h['nvis']}/{h['nv']} P{b['P']:.3f}>{f['P']:.3f}+-{f['eP']:.3f} e{f['e']:.2f} i{f['inc']:.0f} K{f['K']:.1f} q{f['q']:.2f}+-{f['eq']:.2f} m2 {h['m2d']:.2f}>{h['m2f']:.2f} rv {h['c0']:.0f}>{b['cz']:.0f}>{f['cz']:.0f} pos {b['cr']:.0f}>{f['cr']:.0f} alt{min(h['dalt'],9999):.0f} {'exo' if h['exo'] else ''}")
