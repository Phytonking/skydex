"""03906: every OGLE value inside the eclipses of pair A (10.636 d) from 2012 on, with pair B taken out"""
import numpy as np,two
a,b=two.shapes('03906'); P=two.S['03906']['P']; t,y,e=two.ogle('03906'); yr=1995.8+t/365.25; m=two.at(a,t,P[0]); r=y-two.at(b,t,P[1]); r-=np.median(r); p=((t-6000)/P[0])%1
k=(yr>2014)&(m>.4*a.max())
for i in np.flatnonzero(k): print('%.2f phase %.3f light %.3f mag fainter (shape %.3f) pair B phase %.3f'%(yr[i],p[i],r[i],m[i],((t[i]-6000)/P[1])%1))
