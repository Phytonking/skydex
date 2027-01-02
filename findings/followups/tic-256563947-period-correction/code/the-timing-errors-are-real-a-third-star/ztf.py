"""Main eclipse times from the finding's ZTF table, one mean delay per year; shape from the TESS eclipses."""
import csv,numpy as np,pickle
from ecl import raw,T0,P,shape
R=[r for r in csv.DictReader(open('entry/ztf_exposures.csv'))];t=np.array([float(r['BJD_TDB']) for r in R])-2457000;d=np.array([float(r['dmag']) for r in R]);c=np.array([float(r['chi']) for r in R]);o=np.array([r['oid'] for r in R])
# mean TESS main eclipse
X=[];Y=[];T={(r[0],r[1]):r for r in pickle.load(open('ecl.pkl','rb'))[1.5,0]}
for s in(24,25,41,47,48,52,58,59,84,85):
    tt,f,b,_=raw((s,1.5))[2]
    for (q,n),r in T.items():
        if q==s:k=abs(tt-r[2])<.6;u=tt[k]-r[2];v=f[k];m=abs(u)>.38;p=np.polyfit(u[m],v[m],1);X.append(abs(u));Y.append(v/np.polyval(p,u))
X,Y=np.concatenate(X),np.concatenate(Y);g=np.linspace(0,.42,43);S=np.array([np.median(Y[abs(X-a)<.012]) for a in g]);S/=S[-3:].mean()
n=np.round((t-T0)/P);u=t-T0-n*P;k=(abs(u)<.45)&(c<3);print('ZTF points near main eclipses',k.sum())
mod=lambda x:-2.5*np.log10(np.interp(abs(x),g,S))
def chi(s,a,y,q):r=y-a*mod(q-s/1440);e=.018;return np.minimum((r/e)**2,16).sum()
yr=2018+(t+2457000-2458119.5)/365.25
G=np.arange(-60,60,.5);A=np.arange(.8,1.35,.02);C=np.array([[chi(s,a,d[k],u[k]) for s in G] for a in A]);i=np.unravel_index(C.argmin(),C.shape);a=A[i[0]];print('depth in ZTF / TESS %.2f, all years: late %.1f min, misfit %.0f for %d'%(a,G[i[1]],C.min(),k.sum()))
for y in range(2018,2026):
    q=k&(yr>=y)&(yr<y+1);
    if q.sum()<6:continue
    c_=np.array([chi(s,a,d[q],u[q]) for s in G]);j=c_.argmin();h=max(1,c_[j]/max(1,q.sum()-1));w=G[c_<c_[j]+h];print('%d: %d points, %d eclipses, late %+.1f (%.1f to %.1f), sides %d %d'%(y,q.sum(),len(set(n[q])),G[j],w.min(),w.max(),(u[q]<0).sum(),(u[q]>0).sum()))
