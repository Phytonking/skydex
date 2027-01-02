"""Season clocks from the ground against the finding's four curves (linear, quadratic, best draw, archive refit)."""
import numpy as np,pandas as pd
c=pd.read_csv('entry/curve.csv');s=pd.read_csv('c_seas.csv');e=pd.read_csv('entry/events.csv')
# the finding's linear clock, as an offset from 1683.6848 + .51579012 n
P0=.51579012;T0=1683.6848;n=c.cycle.to_numpy();lin=(c.linear_btjd-T0-P0*n).to_numpy()*1440;t=c.linear_btjd.to_numpy()
print('their linear clock minus ours %.3f to %.3f min'%(lin[0],lin[-1]))
M={k:np.polyfit(t,c[v]*0,1)*0 if v is None else c[v].to_numpy() for k,v in dict(quadratic='quadratic_minus_linear_min',best='mode0_minus_linear_min',archive='anchored_minus_linear_min').items()}
for sec,g in e.groupby('sector'):
    m=g.t_mid_btjd.mean();print('TESS sector %d BTJD %.1f: off linear clock %+.2f min | quadratic %+.2f best %+.2f archive %+.2f'%(sec,m,g.linear_oc_min.mean(),*[np.interp(m,t,M[k]) for k in M]))
for nm in('ASASSN_g',):
    q=s[(s.survey==nm)&(s.btjd>1683)]
    print('season clock minus linear clock, and the three curves (min)')
    for _,r in q.iterrows():
        w=abs(t-r.btjd)<45;print('  BTJD %.0f seen %+.2f +- %.2f | quadratic %+.2f best %+.2f archive %+.2f'%(r.btjd,r.shift_min-np.interp(r.btjd,t,lin),r.err_min,*[M[k][w].mean() for k in M]))
