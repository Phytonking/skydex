"""TIC 453098720: rough sizes from the eclipse lengths, and the chart."""
import numpy as np
from scipy.optimize import brentq
from rv import load,rv
from speeds import orb
P,T=3.3798141,3838.00772;M=1.45;a=(M*(P/365.25)**2)**(1/3)*215.03
for full,flat in((.158,.065),(.150,.055),(.165,.075)):
    for boost in(1.05,1.2):
        k=(.133/boost)**.5;A,B=np.sin(np.pi*full/P),np.sin(np.pi*flat/P);b2=((1-k)**2*A*A-(1+k)**2*B*B)/(A*A-B*B);r=A/((1+k)**2-b2)**.5;print('eclipse %.3f d, flat part %.3f d, edge darkening x%.2f: main star %.2f suns wide, companion %.2f, offset %.2f'%(full,flat,boost,r*a,r*a*k,max(b2,0)**.5))
t,v,s=load('c').T;q=[1e-6,0,50.0,45.6];o=abs(v-rv(orb(q,P,T),t))<50;x=((t-T)/P)%1
open('c_speed.csv','w').write('turn,kms\n'+''.join('%.4f,%.1f\n'%(a,b) for a,b in sorted(zip(x[o],v[o]))));g=np.arange(0,1.001,.01);open('c_line.csv','w').write('turn,kms\n'+''.join('%.2f,%.2f\n'%(a,b) for a,b in zip(g,rv(orb(q,P,T),T+g*P))))
