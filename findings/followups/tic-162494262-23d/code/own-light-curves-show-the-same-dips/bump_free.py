"""Dip strengths at every moment after the fitted dips were taken out"""
import pickle,numpy as np,dips as D
from size import tr
S=[]
for s,ap,cs,a,g,e,p,t,y in pickle.load(open('d/scan.pkl','rb')):
    if ap!='mid': continue
    y=y+sum(tr(t-x,.0314,.47,5.84) for x in D.T0+D.P*np.arange(-60,80)); g2,_=D.gpdepth(t,y,p,cs); k=np.isfinite(g2); S.append([s,cs[k],g2[k],1.4826*np.nanmedian(np.abs(g-np.nanmedian(g)))])
