"""Pointing and shared brightness changes from neighbour stars -> d/base.npz. usage: base.py"""
from lib import *
def run(c):
    me=load(ME,c); cad=me['cad']; X=[];Y=[];F=[];N=[]
    for n in NEAR:
        if n==ME or not os.path.exists(f'd/tpf/{n}_{c}.npz'): continue
        s=load(n,c)
        if not 11.5<s['km']<14.6 or min(s['F'].shape[1:])<9: continue
        i=np.searchsorted(s['cad'],cad); i=np.clip(i,0,len(s['cad'])-1); ok=s['cad'][i]==cad
        if ok.mean()<.97: continue
        x,y=centroid(s); f=flux(s,3.5); g=lambda v:np.where(ok,v[i],np.nan); X.append(g(x-np.nanmedian(x)));Y.append(g(y-np.nanmedian(y)));F.append(g(f));N.append(n)
    X,Y,F=map(np.array,(X,Y,F)); print(c,len(N),'neighbours')
    return me,X,Y,F,N
out={}
for c in (101,102):
    me,X,Y,F,N=run(c); t=me['t']; px=np.zeros((len(t),2)); PC=np.zeros((len(t),6)); good=(me['q']&BADQ)==0
    for w in parts(t):
        if w.sum()<50: continue
        def comp(A,k):
            A=A-np.nanmedian(A,1)[:,None]; s=1.4826*np.nanmedian(abs(A),1); A=(A/s[:,None])[np.isfinite(s)&(s>0)]; A=np.where(np.isfinite(A),A,0); A=np.clip(A,-8,8); U,S,V=np.linalg.svd(A,full_matrices=False); print('  part',round(t[w][0],1),'share',np.round(S[:5]**2/np.sum(S**2),2)); return V[:k].T/V[:k].std(1)
        Z=comp(np.r_[X,Y][:,w],2); px[w]=Z
        # shared brightness changes: after slow trends are taken out of each neighbour
        B=trend(t[w]); G=np.where(np.isfinite(F[:,w]),F[:,w],1); R=G-(B@np.linalg.lstsq(B,G.T,rcond=None)[0]).T; PC[w]=comp(R,6)
    out[str(c)]=dict(t=t,px=px,PC=PC,good=good,cad=me['cad'])
np.savez('d/base.npz',**{f'{k}_{a}':v for k,d in out.items() for a,v in d.items()})
