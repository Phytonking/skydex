"""Each star alone in Gaia DR4 visits: does it fade when TESS loses light? Flux in G, BP and RP; also a blind period search with Gaia alone"""
import csv,sys,numpy as np
S={'a':dict(P=2.2154573480266566,T=4346.058717836917,dur=4.878498658287425/24,ing=.23157,T0='5600624576470646016',star={'target':'5600624576470646016','west':'5600624576471088640','south':'5600624576470646784','sw 13.9"':'5600624576470649728','n 16.5"':'5600624576471088384','sw 23.6"':'5600624473391438080'}),
   'b':dict(P=4.86503555047248,T=3015.140246927942,dur=5.0621289237103015/24,ing=.3066,star={'target':'5355277009239501440','northeast':'5355277009239501952','se 16.9"':'5355276940520024832','sw 23.0"':'5355183172784758144','n 29.7"':'5355277009239503488'})}
def load(i,b='g'):
    R=list(csv.DictReader(open(f'd/ep/{i}.csv'))); t=[];f=[];e=[]
    for r in R:
        try: a,c,d=float(r[b+'_obs_time']),float(r[b+'_flux']),float(r[b+'_flux_error'])
        except ValueError: continue
        if np.isfinite([a,c,d]).all() and c>0 and d>0: t.append(a-1802.5); f.append(c); e.append(d)
    t,f,e=map(np.array,(t,f,e)); m=np.median(f); return t,f/m,e/m,m
def trap(t,P,T,dur,ing):
    x=np.abs((t-T+P/2)%P-P/2); h=dur/2; r=ing*dur; return np.clip((h-x)/r,0,1)
def depth(t,f,e,P,T,dur,ing,blank=None):
    m=trap(t,P,T,dur,ing); k=np.ones(len(t),bool) if blank is None else trap(t,P,blank,dur*1.1,ing)==0
    j=0
    for _ in range(8):   # extra scatter from the visits outside eclipse
        w=1/(e**2+j**2); o=k&(m==0); mu=np.sum(w[o]*f[o])/np.sum(w[o]); j=np.sqrt(max((1.4826*np.median(np.abs(f[o]-mu)))**2-np.median(e[o])**2,0))
    w=1/(e**2+j**2); k=k&(np.abs(f-mu)<6*np.sqrt(e**2+j**2)) | (k&(m>0)); X=np.c_[np.ones(k.sum()),-m[k]]; C=np.linalg.inv((X*w[k][:,None]).T@X); z=C@((X*w[k][:,None]).T@f[k]); return z[1]/z[0],np.sqrt(C[1,1]),int((m[k]>.9).sum()),j
def bls(t,f,e,Ps,dur,nph=None):
    """best box at every period; returns signal"""
    w=1/e**2; f=f-np.sum(w*f)/w.sum(); o=np.zeros(len(Ps))
    for i,P in enumerate(Ps):
        x=(t%P)/P; n=int(3*P/dur); q=dur/P; best=0; k=np.argsort(x); xs=np.r_[x[k],x[k]+1]; W=np.r_[0,np.cumsum(np.r_[w[k],w[k]])]; G=np.r_[0,np.cumsum(np.r_[(w*f)[k],(w*f)[k]])]; a=np.arange(n)/n; i0=np.searchsorted(xs,a); i1=np.searchsorted(xs,a+q); s=W[i1]-W[i0]; g=G[i1]-G[i0]; ok=(i1-i0)>=3; v=np.where(ok&(g<0),g*g/np.maximum(s*(1-s/w.sum()),1e-9),0); o[i]=v.max()
    return np.sqrt(o)
if __name__=='__main__':
    for n,c in S.items():
        print('field',n)
        for nm,i in c['star'].items():
            for b in ('g','bp','rp'):
                t,f,e,m=load(i,b); a=depth(t,f,e,c['P'],c['T'],c['dur'],c['ing'],c['T']+c['P']/2); s=depth(t,f,e,c['P'],c['T']+c['P']/2,c['dur'],c['ing'],c['T']); print('  %-10s %-2s visits %3d flux %8.0f  main dip %6.2f +- %.2f %% (%d visits inside)  half an orbit later %6.2f +- %.2f %% (%d)  scatter %.2f%%'%(nm,b,len(t),m,100*a[0],100*a[1],a[2],100*s[0],100*s[1],s[2],100*a[3]))
