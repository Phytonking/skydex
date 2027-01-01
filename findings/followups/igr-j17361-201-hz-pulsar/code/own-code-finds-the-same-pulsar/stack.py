"""Would anyone find the place without knowing it? 256-s pieces, powers added, no orbit, every frequency from 60 to 1200 Hz; also a spin-and-orbit mass check"""
import sys,numpy as np, ev, scipy.fft as SF
from math import pi
for n in ('igr','axj'):
    t=ev.load(n); S=256.; dt=1/2500.; N=int(S/dt); t=t-t[0]; K=int(t[-1]//S); P=0
    for i in range(K):
        u=t[(t>=i*S)&(t<(i+1)*S)]-i*S; h=np.bincount((u/dt).astype(int).clip(0,N-1),minlength=N).astype(np.float32); P=P+np.abs(SF.rfft(h))**2*2/len(u)
    f=np.arange(len(P))/S; k=(f>60)&(f<1200); f,P=f[k],P[k]; Q=(P[:-1]+P[1:]); z=(Q-4*K)/np.sqrt(8*K); o=np.argsort(-z); top=[]
    for i in o:
        if all(abs(f[i]-x[0])>.05 for x in top): top.append((f[i]+.5/S,z[i]))
        if len(top)==4: break
    print(n,K,'pieces,',len(z),'frequencies; highest:',' | '.join('%.3f Hz %.1f sigma'%x for x in top))
    b=np.load(f'd/fine_{n}.npy') if len(sys.argv)<2 else np.load(f'd/best_{n}.npy'); a=b[3]/2/pi/b[1]; fm=4*pi**2*(a*2.99792458e8)**3/6.6743e-11/b[2]**2/1.98841e30; m=.006
    for _ in range(100): m=(fm*(1.4+m)**2)**(1/3)
    M=1.4; A=(6.6743e-11*(M+m)*1.98841e30*b[2]**2/4/pi**2)**(1/3); q=m/M; R=A*.462*(q/(1+q))**(1/3); print('   mass function %.3g Suns, companion at least %.4f Suns = %.1f Jupiters; if it fills its room: %.0f km wide, mean density %.0f g/cm3'%(fm,m,m*1047.57,2*R/1e3,m*1.98841e30/(4/3*pi*R**3)/1e3))
