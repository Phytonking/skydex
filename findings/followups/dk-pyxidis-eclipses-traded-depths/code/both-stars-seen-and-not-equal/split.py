"""Strength of each star's lines on both sides of the orbit: near closest approach star A comes towards us and B moves away; on the long side it is the other way round, with the mean speed kept from the first set. Last: all spectra together, and the same with the light forced to be equal."""
from temp import *
t,D=load();q=qpack(D);S=shape(t,ECC*np.cos(WY),ECC*np.sin(WY))
for KA,KB in((155,130),(150,118),(100,150),(130,145)):
    for T,b in((5,110),(4,110),(1,160)):
        Z=pack(D,grid(D,T,b))
        for n,k in(('closest approach',S<-.9),('long side',S>.55)):
            f=lambda x:ch(Z[k],Z[k],q[k],x+KA*S[k],x-KB*S[k],None,True);X=range(-40,61,5) if n[0]=='c' else (g[1],);g=min((f(x)[0],x) for x in X);c,z=f(g[1]);r=np.array([ch(Z[j:j+1],Z[j:j+1],q[j:j+1],g[1]+KA*S[j:j+1],g[1]-KB*S[j:j+1],None,True)[1] for j in np.where(k)[0]])
            print('KA %d KB %d template %d, %s: %d spectra, mean speed %d, strength A %.2f B %.2f; B stronger in %d'%(KA,KB,T,n,k.sum(),g[1],*z,(r[:,1]>r[:,0]).sum()))
        y=np.ones(len(t),bool);F=lambda x,am=True:ch(Z,Z,q,x+KA*S,x-KB*S,None,am);c,x=min((F(x)[0],x) for x in range(-20,61,5));z=F(x)[1];E=[]
        for x2 in range(-20,61,5):a=at(Z,x2+KA*S)+at(Z,x2-KB*S);E.append((q*q).sum()-(a*q).sum()**2/(a*a).sum())
        print('   all spectra: B/A %.2f, misfit %.0f; equal light +%.0f'%(z[1]/max(z[0],1e-3),c,min(E)-c))
