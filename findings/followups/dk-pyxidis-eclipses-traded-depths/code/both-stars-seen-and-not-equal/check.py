"""Redrawn dates, and planted pairs of stars (real templates, Gaia's dates and noise): which swings and light ratio come back?"""
from temp import *
t,D=load();H=[ECC*np.cos(WY),ECC*np.sin(WY),0.];ST=([150.,130.],[100.,150.])
def both(D,mode,wt=None,hold=None,starts=ST):
    return min((fit(t,D,mode,[*s,*H]+([2.]if mode=='same' else []),hold,wt) for s in starts),key=lambda r:r[1])
def boot(a):m,s=a;w=np.bincount(np.random.default_rng(s).integers(len(t),size=len(t)),minlength=len(t)).astype(float);return a,*both(D,m,w,None,ST[:1])
def plant(a):
    m,(KA,KB,r,TA,TB,bA,bB),s=a;R=np.random.default_rng(100+s);S=shape(t,*H);o=[]
    gA,sA=np.load(f'btpl_{TA}.npy');gB,sB=np.load(f'btpl_{TB}.npy');kA=np.isfinite(sA);kB=np.isfinite(sB);fA=broad(sA[kA],bA)-1;fB=broad(sB[kB],bB)-1
    for j,(lw,W,Q,q) in enumerate(D):y=((np.interp(lw-KA*S[j]/C,gA[kA],fA)+r*np.interp(lw+KB*S[j]/C,gB[kB],fB))/(1+r))*W+R.normal(size=len(lw))*1.05;o.append((lw,W,Q,y-Q@(Q.T@y)))
    return a,*both(o,m,None,(2,3,4))
if __name__=='__main__':
    PL=[(155,130,2.5,5,5,110,110),(100,150,2.5,5,5,110,110),(140,140,1.,5,5,110,110),(155,130,2.5,4,1,110,160)]
    with Pool(9) as p:
        if sys.argv[1]=='boot':
            for a,x,c in p.imap(boot,[(m,s) for m in('free','same') for s in range(36)],1):print('redraw',*a,say(x),'chi2 %.1f'%c,flush=True)
        else:
            for a,x,c in p.imap(plant,[(m,P,s) for P in PL for m in('free','same') for s in range(4)],1):print('planted',a[1],a[0],a[2],'found',say(x),'chi2 %.1f'%c,flush=True)
