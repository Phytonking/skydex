"""phase | blind | near | early | ephem   (radius 2.0 pixels = lowest noise)"""
import sys; from fit import *
from multiprocessing import Pool
R=2.0
def single(s,dur=DUR,st=.0204):
    """numerator and weight of a dip at every time (one at a time), for fast period searches"""
    T=[];N=[];D=[]
    for (t,f,A,ok),Q,sg in zip(s.seg,s.Q,s.sig):
        r=f[ok]-Q@(Q.T@f[ok]); tt=t[ok]
        for x in np.arange(t[0],t[-1],st):
            d=dip(tt,x,dur); 
            if (d<-.5).sum()<3: T.append(x);N.append(0);D.append(0);continue
            d=d-Q@(Q.T@d); T.append(x);N.append(d@r/sg**2);D.append(d@d/sg**2)
    return np.array(T),np.array(N),np.array(D)
def search(T,N,D,Ps,minn=4):
    best=[]
    i0=T.min();full=np.arange(i0,T.max()+.0204,.0204); n=np.zeros(len(full));w=np.zeros(len(full)); k=np.round((T-i0)/.0204).astype(int); k=np.clip(k,0,len(full)-1); n[k]=N;w[k]=D
    for P_ in Ps:
        m=int(np.ceil((full[-1]-i0)/P_))+1; ph=np.arange(0,P_,.0204); ix=np.round((ph[:,None]+P_*np.arange(m))/.0204).astype(int); ok=ix<len(full); ix=np.where(ok,ix,0); a=np.where(ok,n[ix],0).sum(1); b=np.where(ok,w[ix],0); c=(b>0).sum(1); b=b.sum(1); z=np.where((b>0)&(c>=minn),a/np.sqrt(np.maximum(b,1e-9)),-9); j=z.argmax(); best.append((z[j],i0+ph[j]))
    return np.array(best)
PS=np.exp(np.arange(np.log(1.),np.log(18.),5e-4))     # a dip drifts by less than 0.035 d over the 69 days from one period to the next
def scram(a):
    k,T,N,D=a; rng=np.random.default_rng(k); o=np.arange(len(T)); bl=np.array_split(o,max(2,int((T[-1]-T[0])/2.03))); p=rng.permutation(len(bl)); q=np.concatenate([bl[i] for i in p]); return search(T,N[q],D[q],PS)[:,0].max()
def near(n):
    try: s=Star(n,102,R); d=s.depth(EPH); ph=[s.depth(EPH+x)[0] for x in np.linspace(.3,P-.3,40)]; 
    except Exception as e: print('left out',n,repr(e)[:80]); return None
    try: e=Star(n,101,R); de=e.depth(EPH); E=[e.depth([x])[0] for x in np.arange(576.8,582.1,.1)]
    except Exception: de=(np.nan,np.nan);E=[np.nan]; e=None
    km=float(np.load(f'd/tpf/{n}_102.npz')['km']); return n,km,*d,1.4826*np.nanmedian(abs(np.array(ph)-np.nanmedian(ph))),*de,1.4826*np.nanmedian(abs(np.array(E)-np.nanmedian(E))),np.mean(s.sig)*1e6,(np.mean(e.sig)*1e6 if e else np.nan)
if __name__=='__main__':
    w=sys.argv[1]; s=Star(ME,102,R)
    if w=='phase':
        x=np.arange(.25,P-.25,.0175); d=np.array([s.depth(EPH+h)[0] for h in x]); a,e=s.depth(EPH); print('at the dips %.0f +- %.0f; %d other phases: mean %.0f scatter %.0f deepest %.0f highest %.0f -> %.1f sigma'%(a,e,len(x),d.mean(),d.std(),d.max(),d.min(),a/d.std())); print('half an orbit later %.0f +- %.0f'%s.depth(EPH+P/2)); print('odd %.0f +- %.0f even %.0f +- %.0f'%(*s.depth(EPH[1::2]),*s.depth(EPH[::2])))
        for h in (1.5,2,2.5,3.03,3.5,4,5,6): print('length %.1f h: strength %.2f'%(h,(lambda q:q[0]/q[1])(s.depth(EPH,h/24))))
        L=s.clean_light(); ph=(L[:,0]-T0+P/2)%P-P/2; k=abs(ph)<.5; 
        with open('p_fold.csv','w') as o:
            o.write('hours,ppm\n'); [o.write(f'{b*24:.2f},{1e6*(np.median(L[k&(abs(ph-b)<.0104),1])-np.median(L[k&(abs(ph)>.1),1])) if 0 else 1e6*(np.mean(L[k&(abs(ph-b)<.0104),1])-np.mean(L[k&(abs(ph)>.1),1])):.0f}\n') for b in np.arange(-.4,.401,.0208)]
        with open('p_model.csv','w') as o: o.write('hours,ppm\n'); [o.write(f'{b*24:.2f},{dip(np.array([b]),0)[0]*a:.0f}\n') for b in np.arange(-.4,.401,.01)]
    if w=='blind':
        T,N,D=single(s); b=search(T,N,D,PS); i=b[:,0].argmax(); h=abs(PS/P-1)<.01; print('at the entry period: %.3f d strength %.1f'%(PS[h][b[h,0].argmax()],b[h,0].max())); print('best period %.3f d, strength %.1f, first dip %.2f'%(PS[i],b[i,0],b[i,1])); o=abs(PS/PS[i]-1)>.02; o&=abs(PS/PS[i]-.5)>.02; o&=abs(PS/PS[i]-2)>.04; j=np.where(o)[0][b[o,0].argmax()]; print('best other period %.3f, strength %.1f'%(PS[j],b[j,0])); u=search(T,-N,D,PS); print('upside down: strength %.1f at %.3f'%(u[:,0].max(),PS[u[:,0].argmax()]))
        # dips taken out first, so the copies hold no signal
        m=s; q=s.depth(EPH)[0]*1e-6; s2=Star(ME,102,R); 
        for g in s2.seg: g[1]=g[1]-q*sum(dip(g[0],x) for x in EPH)
        s2.clean(); T2,N2,D2=single(s2)
        with Pool(8) as p: z=np.array(p.map(scram,[(k,T2,N2,D2) for k in range(100)])); z1=np.array([]); print('100 scrambled copies without the dips: middle %.1f, strongest %.1f'%(np.median(z),z.max()))
    if w=='near':
        with Pool(8) as p: r=[x for x in p.map(near,NEAR,chunksize=1) if x]
        with open('neighbours.csv','w') as o:
            o.write('epic,kepmag,dip_ppm,plain_err,scatter_other_phases,early_ppm,early_err,early_scatter,noise,early_noise\n'); [o.write(x[0]+','+','.join('%.1f'%y if abs(y)<1e6 else 'nan' for y in x[1:])+'\n') for x in r]
        a=np.array([x[1:] for x in r if x[0]!=ME]); z=a[:,1]/a[:,3]; g=np.isfinite(z); print(g.sum(),'neighbours at the eight dip times: strength middle %.2f, scatter %.2f, strongest %.1f'%(np.median(z[g]),z[g].std(),z[g].max())); i=np.argsort(-z)[:4]; print('  strongest:',[(r2[0],round(r2[2]),round(r2[2]/r2[4],1)) for r2 in sorted((x for x in r if x[0]!=ME),key=lambda x:-x[2]/x[4])[:4]])
        q=(a[:,0]<14.9)&np.isfinite(a[:,4]); print('bright ones (<14.9), middle depth %.0f ppm, mean weighted %.1f'%(np.median(a[q,1]),(a[q,1]/a[q,3]**2).sum()/(1/a[q,3]**2).sum()))
        ze=a[:,4]/a[:,6]; g=np.isfinite(ze); print(g.sum(),'neighbours at the early dip: strength middle %.2f scatter %.2f'%(np.median(ze[g]),ze[g].std())); q=g&(a[:,0]>14.6)&(a[:,0]<15.8); print('  like the target (14.6-15.8):',q.sum(),'depths',np.round(np.sort(a[q,4])),'noise',np.round(np.median(a[q,8])))
    if w=='early':
        # the extra dip of 12 July 2016, in the part of the campaign that the entry did not use; target and similar stars, other pixel circles and settings
        names=[n for n in NEAR if os.path.exists(f'd/tpf/{n}_101.npz') and 14.6<float(np.load(f'd/tpf/{n}_101.npz')['km'])<15.8 and n!=ME]
        for r in (1.5,2.,2.5,3.):
            for npc,deg in ((0,2),(0,3),(3,2),(3,3),(6,3)):
                def one(n):
                    e=Star(n,101,r,npc=npc,deg=deg); g=np.array([e.depth([x])[0] for x in np.arange(576.9,581.9,.1)]); return *e.depth(EPH),np.nanstd(g),e.sig[0]*1e6
                m=one(ME); o=[]
                for n in names:
                    try: o.append(one(n))
                    except Exception as e: pass
                o=np.array(o); o=o[np.isfinite(o[:,0])&(o[:,3]<2500)]; print('r %.1f shared %d power %d | target %.0f +- %.0f (other times scatter %.0f, noise %.0f) | %d similar stars: middle %.0f, scatter %.0f'%(r,npc,deg,*m,len(o),np.median(o[:,0]),o[:,0].std()))
    if w=='ephem':
        T,N,D=single(s,st=.005); 
        def z(p,t,extra=0): 
            x=t+p*np.arange(-9,8); i=np.clip(np.searchsorted(T,x),0,len(T)-1); g=(abs(T[i]-x)<.006); return N[i][g].sum()/np.sqrt(D[i][g].sum())
        p=np.arange(7.40,7.475,.001); t=np.arange(T0-.08,T0+.08,.004); Z=np.array([[z(a,b) for b in t] for a in p]); i,j=np.unravel_index(Z.argmax(),Z.shape); L=np.exp((Z**2-Z.max()**2)/2); L/=L.sum(); pm=(L.sum(1)*p).sum();tm=(L.sum(0)*t).sum(); print('best P %.3f mid %.3f strength %.1f; mean P %.4f +- %.4f, mid %.4f +- %.4f'%(p[i],t[j],Z.max(),pm,np.sqrt((L.sum(1)*(p-pm)**2).sum()),tm,np.sqrt((L.sum(0)*(t-tm)**2).sum())))
