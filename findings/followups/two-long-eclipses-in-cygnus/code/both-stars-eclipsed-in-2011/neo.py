"""NEOWISE W1 of both stars, visit by visit: no visit fell into an eclipse."""
import numpy as np,pandas as pd
for k,T,P,h in(('a',60544.7,2426.3,30),('b',58359.23,878.115,2.8)):
    d=pd.read_csv(f'd/{k}.neo');d=d[(d.w1sigmpro<.1)&(d.qual_frame>0)];x=abs(((d.mjd-T)/P+.5)%1-.5)*P;print(k,'readings',len(d),'closest to an eclipse %.0f d'%x.min(),'in eclipse',(x<h).sum(),'largest visit offset %.3f mag'%abs(d.groupby(np.floor(d.mjd/12)).w1mpro.median()-d.w1mpro.median()).max())
