"""A second eclipse? Dip strength at every phase of the orbit (small circle, and the middle one as a check)"""
import pickle,numpy as np,blind as Q
from cfg import S as CF,N
import dips as D
A=pickle.load(open(f'd/scan_{N}.pkl','rb'))
for ap in ('small','mid'):
    S=[]
    for s,a_,cs,a,g,e,p,t,y in A:
        if a_==ap: k=np.isfinite(g); S.append([s,cs[k],g[k],1.4826*np.nanmedian(abs(g-np.nanmedian(g))),0,0])
    ph=np.arange(.04,.961,.005); z=np.array([Q.strength(S,CF['P'],CF['T0']+f*CF['P'])[:2] for f in ph]); i=z[:,0].argmax(); x=lambda f:Q.strength(S,CF['P'],CF['T0']+f*CF['P'])
    print(ap,'strongest at phase %.3f: %.1f sigma, %.0f ppm; scatter of strengths %.2f | phase 0.5: %.0f +- %.0f ppm | phase 0.64: %.1f sigma, %.0f ppm'%(ph[i],z[i,0],z[i,1],z[:,0].std(),x(.5)[1],abs(x(.5)[1]/x(.5)[0]),*x(.64)[:2]))
