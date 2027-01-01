import pandas as pd,numpy as np,json
u=pd.read_csv('ultracoolsheet_main.csv',low_memory=False); n=lambda c:pd.to_numeric(u[c],errors='coerce')
p=n('plx_formula'); mu=5*np.log10(p)-10; J=n('J_2MASS')+mu; H=n('H_2MASS')+mu; K=n('Ks_2MASS')+mu; sp=n('sptnum_formula')
ok=(p>10)&J.notna()&K.notna()&sp.between(6,22)&(n('plxerr_formula')/p<.1)&(n('Jerr_2MASS')<.15)
T=np.c_[J,H,K][ok]; S=sp[ok].values
def est(m,skip=None):
    d=np.sqrt((((T-m))**2).sum(1)); 
    if skip is not None: d[skip]=99
    k=np.argsort(d)[:25]; return np.median(S[k]),np.percentile(S[k],16),np.percentile(S[k],84)
e=np.array([est(T[i],i)[0]-S[i] for i in range(len(T)) if 9<=S[i]<=18]); print('calib n',len(T),'scatter',np.median(e),np.percentile(np.abs(e),68))
L={'J0613+0144':('3122964286784239232',15.234,14.289,13.653,31.5),'J1751-1559':('4147977542165727488',15.329,14.530,14.138,28.7),'J1856-0552':('4254074298206166400',15.118,14.213,13.473,28.7),'J1912-0142':('4261497479196695424',15.533,14.625,14.047,42.9),'J1518-5336':('5887283338258173056',15.304,14.568,14.227,63.6),'J2008-4524':('6673363199175999360',16.053,15.484,14.890,79.1),'J2217-0556':('2625936102763103872',16.546,16.021,15.768,121.4)}
for k,(i,j,h,kk,d) in L.items():
    m=5-5*np.log10(d); print(k,f'MJ {j+m:.2f} MH {h+m:.2f} MK {kk+m:.2f} J-K {j-kk:.2f}','type (10=L0)',est(np.array([j+m,h+m,kk+m])))
