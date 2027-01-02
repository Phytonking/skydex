"""Chance that the signal of KIC 6775861 is not a planet of this star: python3 odds.py
Planets, brown dwarfs, a second star around the star, a fainter pair bound to it, and pairs in the background are drawn 400,000 times each for a period of 3.30 days; every draw counts by how well it gives the seen depth, length, second dip and odd/even difference.
Assumed rates per star and factor 10 in period, good to a factor of about 2: planets by size in RB below, rarer at short periods; star with star 1.5%, star with brown dwarf 0.7%, fainter bound pair 1.0%, background pair 0.55% for every star inside `rad` arcsec."""
import numpy as np
RB=[(1,1.5,.56),(1.5,2,.46),(2,2.5,.34),(2.5,3,.17),(3,3.5,.07),(3.5,4,.03),(4,6,.014),(6,8,.006),(8,13,.005)]
MG=np.array([5.5,6.5,7.5,8.2,8.9,9.6,10.5,11.2,11.9,12.6,13.2,14.0,14.8,15.7,16.6]); RR=np.array([.80,.72,.66,.59,.50,.446,.36,.30,.26,.217,.19,.156,.137,.12,.10]); mg=lambda R:np.interp(-np.asarray(R),-RR,MG)
def rate(P,big):
    """planets with this period per factor 10, as a share of all planets of 0.5-50 d"""
    x=np.log([.5,1,3,10,50]); y=[0,.001,.035,.24,1] if big else [0,.01,.08,.38,1]; h=.15; return max((np.interp(np.log(P)+h,x,y)-np.interp(np.log(P)-h,x,y))/(2*h)*np.log(10),1e-4)
def area(R1,R2,z):
    a=np.zeros(len(z)); R1,R2=np.broadcast_to(R1,z.shape),np.broadcast_to(R2,z.shape); r,s=np.minimum(R1,R2),np.maximum(R1,R2); k=z<=s-r; a[k]=np.pi*r[k]**2; k=(z>s-r)&(z<s+r); r,s,z=r[k],s[k],z[k]; a[k]=r*r*np.arccos(np.clip((z*z+r*r-s*s)/(2*z*r),-1,1))+s*s*np.arccos(np.clip((z*z+s*s-r*r)/(2*z*s),-1,1))-.5*np.sqrt(np.maximum((-z+r+s)*(z+r-s)*(z-r+s)*(z+r+s),0)); return a
def odds(R,P,dur,dep,edep,S,sec=0.,oe=0.,gs=(),near=20.,rad=.6,g0=20.,n=400000,seed=1):
    """gs: brightness of the Gaia stars within `near` arcsec. -> dict of expected numbers per star, chance of a false positive"""
    g=np.random.default_rng(seed); per=S/max(dep,1e-9)      # strength per unit of depth for dips of this length
    def w(d1,d2,T):
        """how well a draw fits: both as seen at P, and as two equal eclipses of a pair with twice the period"""
        lenf=np.exp(-.5*(np.log(np.maximum(T,.3)/max(dur*.9,.5))/.45)**2); s2=d2*per*np.sqrt(np.clip(T/dur,.2,1)); a=np.exp(-.5*((d1-dep)/edep)**2)*np.exp(-.5*np.clip(s2-max(sec,2.5),0,None)**2)*lenf; return a
    def half(d1,d2,T):
        lenf=np.exp(-.5*(np.log(np.maximum(T,.3)/max(dur*.9,.5))/.45)**2); m=(d1+d2)/2; x=abs(d1-d2)/(2*edep); return np.exp(-.5*((m-dep)/edep)**2)*np.exp(-.5*np.clip(x-max(oe,1.),0,None)**2)*lenf
    def ln(R1,R2,z,a,P): return P/np.pi*24*np.sqrt(np.maximum((R1+R2)**2-z**2,0))/a*.85+.25
    X={}; o=np.ones(n)
    for big in (0,1):
        t=0
        for lo,hi,f in RB:
            if (lo>=2)!=bool(big): continue
            f=f/3 if R<.3 and lo>=2 else f; k=lo*(hi/lo)**g.random(n)/109.1; a=4.2083*R**(1/3)*P**(2/3); z=g.random(n)*(R+k); A=area(R*o,k,z)/(np.pi*R*R); t+=f*rate(P,big)*np.mean(w(A,0*A,ln(R,k,z,a,P))*(R+k)/a)
        X['planet']=X.get('planet',0)+t
    def pair(M1,M2,L1,L2,Lt,r0):
        s=0
        for q,f in ((P,w),(2*P,half)):
            a=4.2083*(M1+M2)**(1/3)*q**(2/3); z=g.random(n)*(M1+M2); A=area(M1,M2,z)/np.pi; d1,d2=A/M1**2*L1/Lt,A/M2**2*L2/Lt; T=ln(M1,M2,z,a,q); D1,D2=np.maximum(d1,d2),np.minimum(d1,d2); s+=r0*np.mean(f(D1,D2,T)*np.minimum(1,(M1+M2)/a))
        return s
    M2=np.maximum(R*g.uniform(.1,1,n),.08); L2=10**(-.4*(mg(M2)-mg(R))); X['own pair']=pair(R*o,M2,o,L2,1+L2,.015)
    M2=g.uniform(.08,.11,n); X['brown dwarf']=pair(R*o,M2,o,0*o,o,.007)
    M1=.1+(max(R,.11)-.1)*g.random(n); M2=np.maximum(M1*g.uniform(.1,1,n),.08); L1,L2=10**(-.4*(mg(M1)-mg(R))),10**(-.4*(mg(M2)-mg(R))); X['bound pair']=pair(M1,M2,L1,L2,1+L1+L2,.010)
    gs=np.asarray(gs,float); num=2*len(gs)*(rad/near)**2; 
    if len(gs): b=g.choice(gs,n)+np.where(g.random(n)<.5,0,g.uniform(0,2.5,n)); M1=g.uniform(.4,1.,n); M2=np.maximum(M1*g.uniform(.1,1,n),.08); f2=10**(-.4*(mg(np.minimum(M2,.8))-mg(np.minimum(M1,.8)))); Lb=10**(-.4*(b-g0)); X['background']=num*pair(M1,M2,Lb/(1+f2),Lb*f2/(1+f2),1+Lb,.0055)
    else: X['background']=0.
    F=sum(v for k,v in X.items() if k!='planet'); return dict({k:float('%.3g'%v) for k,v in X.items()},stars_inside=round(num,4),false=round(F/(F+X['planet']+1e-30),3))
if __name__ == '__main__':
    for size in (.8, 1., 1.25):          # the star could be smaller or larger than 0.469 Suns
        for rad in (.6, 1.5):            # largest distance (arcsec) at which an unseen star could hide
            print('star', round(.469*size, 3), 'Suns, unseen stars inside', rad, 'arcsec:', {k: float(v) for k, v in odds(.469*size, 3.30039, 1.3, .0033, .00034, 9.55, 2.25, .17, gs=[21.2], g0=19.35, rad=rad).items()})
