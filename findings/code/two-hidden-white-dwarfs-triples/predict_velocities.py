# the orbit from positions predicts the velocity curve; compare with a constant velocity
import json,sys,csv,math,os,numpy as np; sys.path[:0]=['lib','wob','hvy']; import orbit as O; from f import mass,rvshape; from b import rows,rob; from concurrent.futures import ProcessPoolExecutor as X
def rv(i):
    p=f'tri/rvc/{i}_EPOCH_PARAMETERS_RVS_SINGLE.csv'
    if not os.path.exists(p): return np.zeros((0,3))
    R={r['transit_id']:(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open(p)) if r['rv_validity_flag']=='true' and r['radial_velocity'] and r['radial_velocity_error']}
    return np.array(sorted(R.values())).reshape(-1,3)
def con(v,e): w=e**-2; m=np.sum(w*v)/w.sum(); return float(np.sum(w*(v-m)**2)),m
def kep(R):  # best Kepler orbit from velocities alone, periods 0.5 d to 12 yr
    t,v,e=R.T; w=1/e; n=len(t); best=(1e9,)
    f=np.arange(1/12,365.25/1.0,.06); o=[]
    for k in range(0,len(f),4000):
        ph=2*np.pi*f[k:k+4000,None]*t; A=np.stack([np.ones_like(ph),np.cos(ph),np.sin(ph)],2)*w[None,:,None]; H=np.einsum('kil,kim->klm',A,A)+1e-9*np.eye(3); g=np.einsum('kil,i->kl',A,v*w); x=np.linalg.solve(H,g[...,None])[...,0]; o.append(np.sum((v*w)**2)-np.einsum('kl,kl->k',g,x))
    c=np.concatenate(o); j=np.argsort(c)[:1][0]; return float(c[j]),365.25/f[j],float(np.sort(c)[int(len(c)*.001)])
def one(z):
    R=rv(z['id']); 
    if len(R)<8: return dict(z,nrv=len(R))
    e=np.hypot(R[:,2],.3); c0,m=con(R[:,1],e); l=np.polyfit(R[:,0],R[:,1],1,w=1/e); cl=float(np.sum(((R[:,1]-np.polyval(l,R[:,0]))/e)**2)); ck,Pk,_=kep(np.column_stack([R[:,0],R[:,1],e])); z=dict(z,nrv=len(R),c0=c0,cl=cl,slope=float(l[0]),ck=ck,Pk=Pk,amp=float(np.ptp(R[:,1])))
    if not z.get('P') or z['n']<20 or z['Fz']<20: return z
    d=O.reduce_epochs(rows(z['id'])); s=np.hypot(d['s'],z['fl']); best=None
    from b import fit
    F=fit(d,s)[0]; P,ec,T=F[1],F[2],F[3]*F[1]; TI=np.array(F[4][-4:]); a,inc=O.campbell(*TI); K=2*math.pi*(a/F[4][2])*math.sin(math.radians(inc))/P/math.sqrt(1-ec*ec)*4.74047; sh=K*rvshape(R[:,0],P,ec,T,TI)
    r=[(con(R[:,1]-sg*sh,e)[0],sg) for sg in(1,-1)]; z['cp'],z['sg']=min(r); z['K']=K; z['cpx']=max(r)[0]; z['PP'],z['ee'],z['aa'],z['ii'],z['mm']=P,ec,a,inc,mass(a,P,F[4][2],z['m']); return z
def safe(z):
    try: return one(z)
    except Exception as q: return dict(z,nrv=-1,err=str(q)[:100])
if __name__=='__main__':
    Z=json.load(open('tri/e.json'))
    with X() as x: Y=list(x.map(safe,Z))
    json.dump(Y,open('tri/g.json','w')); print(len(Y),'errors',sum(y['nrv']<0 for y in Y),[y.get('err') for y in Y if y['nrv']<0][:2])
    q=[y for y in Y if y.get('cp') is not None and y['Fz']>20 and y['c0']-y['cp']>20]; q.sort(key=lambda y:-(y['c0']-y['cp']))
    print('positions predict velocities:',len(q))
    for y in q[:60]: print(y['id'],f"{1000/y['p']:.0f}pc G{y['G']:.1f} m{y['m']:.2f} over{y['over']:.1f} sep{y['sep']:.1f} n{y['n']}/{y['nrv']} Fz{y['Fz']:.0f} P{y['PP']:.2f} e{y['ee']:.2f} a{y['aa']:.2f} i{y['ii']:.0f} m2 {y['mm']:.2f} K{y['K']:.1f} rv const {y['c0']:.0f} line {y['cl']:.0f} pred {y['cp']:.0f} wrongsign {y['cpx']:.0f} kep {y['ck']:.0f}@{y['Pk']:.1f}d amp {y['amp']:.0f} exo {','.join(y['exo'])}")
