"""Free search 2-15 d with no spot model: only independent errors, and zero points"""
import numpy as np
from gp import *
for U in('hep','h'):
    t,v,e,I=load(U); F=np.arange(1/15.,1/2.,1/(t[-1]-t[0])/5)
    for nm,pl in(('nothing in the model',''),('b in the model','b')):
        b=design(t,I,pl=pl); s=np.sqrt(e**2+2.5**2); B=b/s[:,None]; y=v/s; c0=((y-B@np.linalg.lstsq(B,y,rcond=None)[0])**2).sum(); x=[]
        for f in F: A=np.c_[B,np.sin(2*np.pi*f*t)/s,np.cos(2*np.pi*f*t)/s]; x.append(c0-((y-A@np.linalg.lstsq(A,y,rcond=None)[0])**2).sum())
        x=np.array(x); o=[]
        for _ in range(6): k=x.argmax(); o.append('%.4f d (%.0f)'%(1/F[k],x[k])); x[abs(F-F[k])<.0015]=0
        print(U,nm,':',', '.join(o))
