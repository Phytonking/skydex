import numpy as np,pandas as pd
s=pd.read_csv('c_seas.csv');c=pd.read_csv('entry/curve.csv');F=pd.read_csv('entry/forecast.csv')
yr=lambda t:2014.94+t/365.25
g=s[(s.survey=='ASASSN_g')&(s.err_min<1)];pd.DataFrame(dict(x=yr(g.btjd).round(3),y=(g.shift_min+1.37+.37).round(2))).to_csv('c_a.csv',index=False)
e=pd.read_csv('entry/events.csv').groupby('sector').agg(x=('t_mid_btjd','mean'),y=('linear_oc_min','mean'));pd.DataFrame(dict(x=yr(e.x).round(3),y=e.y.round(2))).to_csv('c_b.csv',index=False)
k=(c.linear_btjd<4450);d=c[k][::3]
for n,v in(('m','mode0_minus_linear_min'),('r','anchored_minus_linear_min')):pd.DataFrame(dict(x=yr(d.linear_btjd).round(3),y=d[v].round(2))).to_csv(f'c_{n}.csv',index=False)
