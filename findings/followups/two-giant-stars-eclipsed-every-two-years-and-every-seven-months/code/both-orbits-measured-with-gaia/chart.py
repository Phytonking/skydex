import numpy as np,pandas as pd
from duo import mk
s=mk('cep');b=np.genfromtxt('c_cep.csv',delimiter=',')[0][2:];P,T=b[:2];x=(s.T-T+P/2)%P-P/2
pd.DataFrame(dict(x=x.round(2),y=s.V.round(1))).sort_values('x').to_csv('c_rv.csv',index=False);u=np.arange(-106,107,4.);pd.DataFrame(dict(x=u,y=s.speed(b,T+u).round(2))).to_csv('c_mod.csv',index=False)
