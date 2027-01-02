"""Which of the finding's curves do 2018-2026 follow, when will the eclipses of 2027 come, and how good was the same recipe in the past?"""
import numpy as np,pandas as pd
from wave import *
G=pd.read_csv('c_chunks.csv');T=pd.read_csv('c_tess.csv');J=1.6;ZG=-.37   # ASAS-SN g runs .37 min early against TESS (orbit.py)
c=pd.read_csv('entry/curve.csv');t=c.linear_btjd.to_numpy();lin=(t-T0-P0*c.cycle).to_numpy()*1440;F=pd.read_csv('entry/forecast.csv')
CV={'linear':lin,'quadratic':lin+c.quadratic_minus_linear_min,'best draw':lin+c.mode0_minus_linear_min,'archive refit':lin+c.anchored_minus_linear_min}
g=G[(G.s=='g')&(G.t>1684)]
for nm,v in CV.items():
    d=g.y.to_numpy()-ZG-np.interp(g.t,t,v);w=1/(g.e**2+J**2).to_numpy();m=(w*d).sum()/w.sum();r=(g.t>3600).to_numpy();l=(g.t>4050).to_numpy()
    print('%-14s ASAS-SN after Aug 2019: chi2 %.0f (own zero point %.0f) of %d | mean miss since mid-Oct 2024 %+.2f, in 2026 %+.2f +- %.2f min'%(nm,(w*d*d).sum(),(w*(d-m)**2).sum(),len(g),(w*d)[r].sum()/w[r].sum(),(w*d)[l].sum()/w[l].sum(),w[l].sum()**-.5))
A=pd.concat([G,T],ignore_index=True);d0=pd.read_csv('entry/draws0.csv');P,tp,e=419.5,1068.,.342
def pred(D,deg,x,t1=None):
    """drift of order deg over readings after t1, wave of fixed period and periastron and free size and angle from ALL of D"""
    q=D if t1 is None else D[D.t>t1];z=np.zeros(3);j=np.where(q.s=='T',.25,J);w=1/np.hypot(q.e,j).to_numpy();u=sorted(set(q.s)-{'T'});X=np.array([((q.t-3500)/1000)**i for i in range(deg+1)]+[(q.s==s)*1. for s in u]).T
    om,K=np.radians(299.),1.85;f=lambda a:(lambda k:K*(np.sin(om)*k[0]+np.cos(om)*k[1]))(kep(np.asarray(a,float),P,e,tp));y=q.y.to_numpy()-f(q.t);c=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0];return sum(c[i]*((np.asarray(x)-3500)/1000)**i for i in range(deg+1))+f(x),c
rec=dict(all4=(4,None),all5=(5,None),last6y2=(2,1),last4y2=(2,2),last3y1=(1,3))
def tcut(D,m):return None if m is None else D.t.max()-{1:2200,2:1500,3:1100}[m]
print('look-back: predict the year after each cut, mean miss (min)')
for cut in(2900,3300,3650,4050):
    D=A[A.t<cut];N=A[(A.t>cut)&(A.t<cut+370)&(A.s=='g')];w=1/(N.e**2+J**2).to_numpy();o=[]
    for nm,(dg,m) in rec.items():p,_=pred(D,dg,N.t.to_numpy(),tcut(D,m));r=N.y.to_numpy()-ZG-p;o.append('%s %+.1f'%(nm,(w*r).sum()/w.sum()))
    print('  cut %d: '%cut,', '.join(o),'| (+-%.1f)'%(w.sum()**-.5))
k0=5299
print('primary eclipses, minutes after the finding\'s linear clock')
for cyc in(5299,5400,5500,5600,5700,5800,5900):
    f=F[F.cycle==cyc].iloc[0];x=f.linear_btjd;o=[]
    for nm,(dg,m) in rec.items():p,_=pred(A,dg,np.array([x]),tcut(A,m));o.append(p[0]-(x-T0-P0*cyc)*1440)
    print(' ',f.date_tdb,'%.4f'%x,'recipes',' '.join('%+.1f'%v for v in o),'| finding: quadratic %+.1f best %+.1f archive %+.1f'%(f.quadratic_minus_linear_min,f.mode0_map_minus_linear_min,f.mode0_archive_anchored_minus_linear_min))
