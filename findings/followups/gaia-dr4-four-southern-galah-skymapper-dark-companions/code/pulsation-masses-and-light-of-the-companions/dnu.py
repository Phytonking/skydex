"""Large separation from the joint spectrum: comb of l=0,1,2 humps placed by the universal red-giant pattern, slid in Dnu. Shuffle test: same search with the spectrum shifted/scrambled in blocks."""
import csv,numpy as np
from ps import load
from astropy.timeseries import LombScargle
from scipy.ndimage import gaussian_filter1d,median_filter
def spec(L,f):
    t=np.concatenate([l[1] for l in L]);y=np.concatenate([l[2] for l in L]);s=np.concatenate([np.full(len(l[1]),np.sqrt(np.mean(np.diff(l[2])**2)/2)) for l in L])
    return LombScargle(t,y,s,fit_mean=False,center_data=False).power(f*.0864,normalization='psd',assume_regular_frequency=True)
def comb(f,D,nm,w):
    e=.634+.63*np.log10(D);x=(f/D-e);a=.008*(nm/D-e);n0=nm/D
    x=x-a/2*(np.round(x)-(n0-e))**2
    g=lambda c,s:np.exp(-.5*(((x-c+.5)%1-.5)/s)**2)
    T=g(0,.035)+.7*g(-.125,.035)+g(.5,.06)*.9
    return T
def score(f,S,nm,w,DD):
    W=np.exp(-.5*((f-nm)/w)**2);o=[]
    for D in DD:
        T=comb(f,D,nm,w);T=T-np.sum(W*T)/W.sum();o.append(np.sum(W*T*S)/np.sqrt(np.sum(W*W*T*T)))
    return np.array(o)
def run(r):
    n,name,nm,w=r['tic'],r['name'],float(r['numax']),float(r['width']);D0=.267*nm**.76;st=.02;f=np.arange(nm-3.2*w-2*D0,nm+3.2*w+2*D0,st);S=spec(load(n),f);S=S/median_filter(S,int(2.5*D0/st)|1)*np.log(2);S=gaussian_filter1d(np.minimum(S,12),.008*D0/st+2)
    w=max(w,1.3*D0);DD=D0*np.arange(.78,1.28,.002);s=score(f,S,nm,w,DD);i=s.argmax();j=slice(max(i-3,0),i+4);p=np.polyfit(DD[j],s[j],2);D=-p[1]/2/p[0] if p[0]<0 else DD[i]
    rng=np.random.default_rng(1);B=int(.15*D0/st);m=len(S)//B;N=[]
    for _ in range(100):
        q=rng.permutation(m);Z=np.concatenate([S[b*B:b*B+B] for b in q]+[S[m*B:]]);N.append(score(f,Z,nm,w,DD[::3]).max())
    # error: halves of the sectors
    L=load(n);h=[]
    for a in(0,1):
        Q=spec(L[a::2],f);Q=Q/median_filter(Q,int(2.5*D0/st)|1)*np.log(2);Q=gaussian_filter1d(np.minimum(Q,12),.008*D0/st+2);h.append(DD[score(f,Q,nm,w,DD).argmax()])
    return [n,name,round(nm,2),round(D0,3),round(D,3),round(h[0],3),round(h[1],3),round(s[i],3),round(float(np.mean(N)),3),sum(x>=s[i] for x in N)]
if __name__=='__main__':
    from multiprocessing import Pool
    R=list(csv.DictReader(open('numax.csv')));M={r['tic']:r for r in csv.DictReader(open('controls.csv'))}
    w=csv.writer(open('dnu.csv','w'));w.writerow('tic,name,numax,expected,dnu,half1,half2,score,shuffled_mean,shuffles_as_high'.split(','))
    with Pool(9) as P:
        for o in P.imap(run,R,chunksize=1):print(*o,'| published',M.get(o[0],{}).get('dnu_M21'),flush=True);w.writerow(o)
