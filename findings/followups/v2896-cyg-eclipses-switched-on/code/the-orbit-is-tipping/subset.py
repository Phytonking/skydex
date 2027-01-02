"""The same choice, tilt or extra light, with sectors left out."""
import tilt
from tilt import *
def job2(a):
    lab,ss,mode=a;tilt.SS=ss;r=tilt.job((mode,1,.3,2.5,None));return lab,mode,r[1],r[2][3+len(ss):]
if __name__=='__main__':
    S=[('without the 30-minute sectors',[41,54,55,75,81,82]),('only 200-second and 30-minute sectors',[14,15,75,81,82])]+[('without %d'%x,[s for s in SS if s!=x]) for x in SS]
    with Pool(4) as p:R=p.map(job2,[(l,s,m) for l,s in S for m in('light','tilt')],1)
    for (l,_,c,_),(_,_,d,q) in zip(R[::2],R[1::2]):print('%-40s tilt fits better by %4.0f (chi2 %.0f); tilts'%(l,c-d,d),q[:-1].round(2))
