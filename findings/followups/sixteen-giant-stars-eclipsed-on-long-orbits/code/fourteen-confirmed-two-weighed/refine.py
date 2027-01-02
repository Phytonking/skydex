"""Ground light only (ASAS-SN, ASAS-3, ZTF): best dip near each Gaia dip for every period the Gaia orbit allows, against the same search at other places in the orbit."""
import numpy as np,pandas as pd,multiprocessing as mp
from fold import cat,dip,L,ser
from scipy.ndimage import median_filter
def prep(k):
    d=ser(k);o=[]
    for s,q in d.groupby('s'):
        q=q.sort_values('t').copy();t=q.t.to_numpy();m=q.m.to_numpy();b=np.array([np.median(m[abs(t-x)<60]) for x in t]);q['m']=m-b;sc=1.48*np.median(abs(q.m))+.003;q['e']=sc;q=q[(q.m>-4*sc)&(q.m<1.)];o.append(q)
    return pd.concat(o)
def search(t,m,e,T0,P0,sP,halfw,Ps,dT):
    """best significance over period, middle and length; each eclipse gets its own extra scatter of 0.3 of the noise floor"""
    best=(0,)
    w=1/e**2
    for P in Ps:
        x=((t-T0)/P+.5)%1-.5;x=x*P
        k=abs(x)<dT+halfw.max();xx,mm,ww,cc=x[k],m[k],w[k],np.round((t[k]-T0)/P)
        for h in halfw:
            for c in np.arange(-dT,dT+.01,max(h/3,.3)):
                i=abs(xx-c)<h
                if i.sum()<3:continue
                W=ww[i].sum();D=(ww[i]*mm[i]).sum()/W;z=D*np.sqrt(W)
                if z>best[0]:
                    n=len(set(cc[i]));best=(z,D,P,T0+c,h,int(i.sum()),n)
    return best
def job(a):
    k,i=a;r=cat.iloc[i];P0=r.orbit_days;sP=max(r.orbit_error_days,.0003*P0);D=dip[dip.gaia_dr4==r.gaia_dr4];d=prep(k);t,m,e=d.t.to_numpy(),d.m.to_numpy(),d.e.to_numpy();span=4500;o=[]
    hw=np.array([1,1.6,2.5,4,6.3,10.]);hw=hw[hw<P0*.05]
    Ps=P0+np.linspace(-3,3,41)*sP
    for c in 'AB':
        q=D[D.conjunction==c]
        if len(q)==0:continue
        # anchored at the best Gaia dip (deepest), so the period only acts on other cycles
        j=q.depth_g.idxmax();T=q.mjd[j]-56999.5;dT=min(6.,.03*P0);b=search(t,m,e,T,P0,sP,hw,Ps,dT)
        ctl=[search(t,m,e,T+u,P0,sP,hw,Ps[::1],dT)[0] for u in np.linspace(.07*P0,.93*P0,24) if min(abs(((T+u-(x.mjd-56999.5))/P0+.5)%1-.5)*P0 for x in D.itertuples())>.05*P0]
        o.append((k,r['name'],r.status,c,q.depth_g.max(),*b,np.median(ctl),max(ctl),len(ctl)))
    return o
if __name__=='__main__':
    with mp.Pool(8) as po:R=[x for o in po.imap(job,[(l[0],i) for i,l in enumerate(L)]) for x in o]
    f=pd.DataFrame([x for x in R if len(x)==15],columns='k,name,status,conj,gaia_dip,z,depth,P,T,halfw,nights,eclipses,ctl_med,ctl_max,nctl'.split(','));f.to_csv('c_refine.csv',index=False,float_format='%.4f');print(f.round(3).to_string())
