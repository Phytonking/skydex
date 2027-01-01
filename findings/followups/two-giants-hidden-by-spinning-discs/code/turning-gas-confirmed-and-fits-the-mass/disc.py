"""Do the speed of the gas, the length of the eclipse and the mass of the companion fit together? For each mass of the visible star: companion mass from the swing, size of the dark body from the eclipse, speed of gas circling there"""
import csv,numpy as np,orb as O
from scipy.optimize import brentq
ST=np.load('d/start.npy',allow_pickle=True).item(); AU=149597870.7
for s,K,sK in (('A',57.6,1.5),('B',58.1,1.5)):
    P=O.PER[s]; _,ex,ey,_=ST[s,'noCa']; e=np.hypot(ex,ey); f=O.fm(K,P,e); T14,T12=np.load(f'd/lc_{s}.npy')[2:4]
    r=[(float(a),float(b)) for a,b in np.genfromtxt(f'p_{s}.csv',delimiter=',')[1:]]; far=[(abs(d),abs(u)) for d,u in r if abs(d)>20]
    print(s,'mass function %.1f, stretch %.2f, eclipse %.0f d, way in %.0f d; gas more than 20 d from the middle: %.0f km/s at %.0f d'%(f,e,T14,T12,np.median([u for _,u in far]),np.median([d for d,_ in far])))
    for M1 in (.5,1,2,4,8):
        M2=brentq(lambda m:m**3/(M1+m)**2-f,.1,200); q=M1/M2; a=((M1+M2)*(P/365.25)**2)**(1/3); v=2*np.pi*a*AU/(P*86400)/np.sqrt(1-e*e)*(1+ey); half=v*T14/2*86400/AU; r1=v*T12/2*86400/AU; rd=half-r1; rl=lambda q:a*.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3)))*(1-e); x=np.median([d for d,_ in far])*86400*v/AU; u=np.median([w for _,w in far])
        print('   star %4.1f Suns -> companion %4.1f | distance %.2f AU, speed across %.0f km/s | star radius %.2f AU (%.0f Suns), disc radius %.2f AU; room around companion %.2f, around star %.2f | circling speed at the disc edge %.0f, at the place of the gas %.0f km/s; seen %.0f | mass needed for the gas %.1f'%(M1,M2,a,v,r1,r1*215,rd,rl(1/q),rl(q),29.78*np.sqrt(M2/rd),29.78*np.sqrt(M2/x),u,(u/29.78)**2*x))
