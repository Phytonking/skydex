"""Is there a third star in the spectra that does not move? Two sets of lines of free common shape: one on the orbit, one standing still. Planted stars show what would be seen."""
import numpy as np
O=np.load('spec.npy');C=np.load('ccf.npy');k=O[:,10]==0;O,C=O[k],C[k];DV=.5;V=np.arange(-40,60.1,DV);v=O[:,2];air=O[:,3]
U=(V>-22)&(V<46);G=np.arange(-60,60.1,DV)
def sm(M):return M
def shape(C):  # mean line, centred
    m=np.mean([np.interp(G+x,V,c,left=np.nan,right=np.nan) for x,c in zip(v,C)],0);return np.nan_to_num(m,nan=np.nanmedian(m))
def test(C,v0):
    """share of a standing star with the same line shape, at speed v0 (moved by the night shift), fitted together with the mean line"""
    A=shape(C);x=0
    for _ in range(25):
        num=den=0;B=[np.interp(V-(v0+a),G,A) for a in air];M=[np.interp(V-u,G,A) for u in v]
        # difference between nights kills whatever is common
        D=[];E=[]
        for c,m,b in zip(C,M,B):D.append((c-m)[U]);E.append((b-m)[U])
        # part of the standing star that went into the mean line
        Eb=np.array(E);Es=np.mean([np.interp(G+u,V,np.interp(V-(v0+a),G,A)-np.interp(V-u,G,A)) for u,a in zip(v,air)],0);Eb=Eb-np.array([np.interp(V-u,G,Es)[U] for u in v]);D=np.array(D);D=D-D.mean(1)[:,None];Eb=Eb-Eb.mean(1)[:,None];x=(D*Eb).sum()/(Eb*Eb).sum();break
    r=D-x*Eb;return x,r.std()
def plant(x,v0):
    A=shape(C);return np.array([(1-x)*c+x*np.interp(V-(v0+a),G,A) for c,a in zip(C,air)])
if __name__=='__main__':
    print('real spectra: share of light of a standing star at',' | '.join('%d km/s %+.4f'%(s,test(C,s)[0]) for s in range(0,26,2)))
    al=[test(C,s)[0] for s in np.arange(-15,40,1)];print('largest anywhere %.4f, scatter %.4f'%(max(al),np.std(al)))
    for x in(.005,.01,.02,.05,.1):print('planted %.3f:'%x,' '.join('at %d: %.4f'%(s,test(plant(x,s),s)[0]-test(C,s)[0]) for s in(4,8,12,16,20)))
    for j in(0,2,6):print('line slant against speed: correlation %.2f'%np.corrcoef(O[:,7],v)[0,1]) if j==0 else None
    print('line slant scatter %.3f km/s, width %.3f +- %.3f km/s, width against speed: correlation %.2f'%(O[:,7].std(),O[:,5].mean(),O[:,5].std(),np.corrcoef(O[:,5],v)[0,1]))
    from spec import bis,peak
    for x in(.02,.05,.1,.2):
        Q=plant(x,12.1);b=[];w=[];u=[]
        for c in Q:p=peak(V,c);b.append(bis(V,c,p));w.append(p[2]);u.append(p[1])
        print('planted star of %.0f%% standing at 12.1: slant scatter %.3f, width scatter %.3f, swing seen %.2f of the true one'%(100*x,np.std(b),np.std(w),np.ptp(u)/np.ptp(v)))
