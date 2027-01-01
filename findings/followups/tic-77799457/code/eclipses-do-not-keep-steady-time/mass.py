"""Mass from sizes, brightness and Gaia distance: unknowns are total mass, temperature and dust; data are G, BP-RP, J, H, K and the parallax. Dwarf table of Pecaut & Mamajek."""
import numpy as np
from scipy.optimize import least_squares
Q=[l.split() for l in open('d/eem.txt')]; h=next(i for i,l in enumerate(Q) if l and l[0]=='#SpT'); H=Q[h]; T=[]
for l in Q[h+1:]:
    if len(l)<len(H) or l[0][:1] not in 'AFG' or not l[0].endswith('V'): continue
    try: T.append([float(l[H.index(k)]) for k in ('Teff','R_Rsun','M_G','Bp-Rp','M_J','M_Ks','J-H','Msun')])
    except ValueError: pass
T=np.array(sorted(T)); I=lambda te,k:np.interp(te,T[:,0],T[:,k])
B=np.load('d/pboot.npy'); P=7.699712; OBS=np.array([14.9655,1.1983,13.341,13.091,12.920]); EO=np.array([.03,.03,.04,.04,.04])
def pred(x,r1,r2,J,plx):
    m,t1,av=x; a=4.2084*P**(2/3)*m**(1/3); R=(a*r1,a*r2); t2=t1*J**(1/4.6); L={k:[] for k in range(4)}; dm=5*np.log10(100/plx); out=[]
    Mg=[I(t,2)-5*np.log10(r/I(t,1)) for t,r in ((t1,R[0]),(t2,R[1]))]; Mj=[I(t,4)-5*np.log10(r/I(t,1)) for t,r in ((t1,R[0]),(t2,R[1]))]; Mk=[I(t,5)-5*np.log10(r/I(t,1)) for t,r in ((t1,R[0]),(t2,R[1]))]; Mh=[j-I(t,6) for j,t in zip(Mj,(t1,t2))]
    c=lambda M:-2.5*np.log10(sum(10**(-.4*np.array(M)))); f=10**(-.4*np.array(Mg)); col=(f@[I(t1,3),I(t2,3)])/f.sum()
    return np.array([c(Mg)+dm+.79*av,col+.415*av,c(Mj)+dm+.282*av,c(Mh)+dm+.18*av,c(Mk)+dm+.114*av]),R,t2
def fit(r1,r2,J,plx,obs): 
    s=least_squares(lambda x:(pred(x,r1,r2,J,plx)[0]-obs)/EO,[2.6,6500,.5],x_scale=[.2,200,.1],bounds=([.5,5000,0],[8,9500,3])); return s.x,s.fun
if __name__=='__main__':
    b0=np.median(B,0); x,f=fit(b0[2],b0[3],b0[8],.434,OBS); print('best total mass %.2f T1 %.0f dust AV %.2f; misses in sigma'%tuple(x),np.round(f,1)); r=np.random.default_rng(1); S=[]
    for _ in range(1500): b=B[r.integers(len(B))]; x,f=fit(b[2],b[3],r.normal(b[8],.03),r.normal(.434,.020),OBS+r.normal(0,1,5)*EO); _,R,t2=pred(x,b[2],b[3],b[8],.434); S.append([x[0],x[1],t2,x[2],*R,4.2084*P**(2/3)*x[0]**(1/3)])
    S=np.array(S); K=2*np.pi*S[:,6]*695700/(P*86400*np.sqrt(1-.1745**2))
    for n,v in zip(('total mass','T1','T2','AV','R1','R2','distance between stars','K1+K2'),(*S.T,K)): print(n,'%.3f 95%% %.3f to %.3f'%(np.median(v),*np.percentile(v,[2.5,97.5])))
    for m in (1.6,2.,2.4,2.8,3.4): s=least_squares(lambda y:(pred([m,*y],b0[2],b0[3],b0[8],.434)[0]-OBS)/EO,[6500,.5],x_scale=[200,.1]); print('mass fixed %.1f: misfit %.1f T1 %.0f AV %.2f; normal dwarf at T1 %.2f Msun %.2f Rsun, here R1 %.2f'%(m,2*s.cost,*s.x,I(s.x[0],7),I(s.x[0],1),4.2084*P**(2/3)*m**(1/3)*b0[2]))
    # both stars must have the mass that normal dwarfs have at their temperature
    def ms(b,J,plx,obs):
        g=lambda y:np.array([I(y[0],7)+I(y[0]*J**(1/4.6),7),*y]); s=least_squares(lambda y:(pred(g(y),b[2],b[3],J,plx)[0]-obs)/EO,[7000,1.],x_scale=[200,.1],bounds=([5500,0],[9500,3])); return g(s.x),2*s.cost
    x,c=ms(b0,b0[8],.434,OBS); print('normal dwarfs: total %.2f T1 %.0f AV %.2f misfit %.1f'%(*x,c)); M=[]
    for _ in range(600):
        b=B[r.integers(len(B))]; J=r.normal(b[8],.03); x,c=ms(b,J,r.normal(.434,.020),OBS+r.normal(0,1,5)*EO); a=4.2084*P**(2/3)*x[0]**(1/3); M.append([I(x[1],7),x[0]-I(x[1],7),x[1],x[1]*J**(1/4.6),a*b[2],a*b[3],x[2],a,2*np.pi*a*695700/(P*86400*np.sqrt(1-.1745**2)),I(x[1],1)])
    for n,v in zip(('M1','M2','T1','T2','R1','R2','AV','distance between stars','K1+K2','normal radius at T1'),np.array(M).T): print('  ',n,'%.3f 95%% %.3f to %.3f'%(np.median(v),*np.percentile(v,[2.5,97.5])))
