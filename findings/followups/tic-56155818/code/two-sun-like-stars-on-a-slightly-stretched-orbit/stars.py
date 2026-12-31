"""Which pairs of normal dwarfs fit the measured size of the stars relative to the orbit, the colour and the Gaia distance?"""
import numpy as np
q=np.load('d/q.npy'); W=np.load('d/W.npy'); Q=[l.split() for l in open('d/eem.txt')]; h=next(i for i,l in enumerate(Q) if l and l[0]=='#SpT'); H=Q[h]; T=[]
for l in Q[h+1:]:
    if len(l)>=30 and l[0][-1]=='V' and l[0][0] in 'AFGK':
        try: T.append((float(l[H.index('Msun')]),float(l[H.index('R_Rsun')]),float(l[H.index('M_G')]),float(l[H.index('Bp-Rp')]),float(l[1]),l[0]))
        except ValueError: pass
T=sorted(T); m,R,MG,C,Te=np.array([t[:5] for t in T]).T; P=q[1]; s=W[:,2]+W[:,3]; print('size sum / orbit measured %.4f (95%% %.4f to %.4f)'%(q[2]+q[3],*np.percentile(s,[2.5,97.5]))); G,BR=17.1009,1.0796; plx,ep=.23605+.04,.0447
for M in (.8,.9,.95,1.,1.05,1.1,1.2,1.3,1.4):
    f=lambda y:np.interp(M,m,y); a=4.2083*(2*M*P*P)**(1/3); e=BR-f(C); AG=1.9*e; d=10**((G-(f(MG)-.7526)-AG+5)/5)/1000; K=212.9*(M/ P)**(1/3)*(.5**(2/3)); print('two stars of %.2f Suns: orbit %.1f Rsun, size sum / orbit %.4f, T %.0f K, dust A_G %.2f, distance %.1f kpc = parallax %.3f (Gaia %.3f+-%.3f), speeds +-%.0f km/s'%(M,a,2*f(R)/a,f(Te),AG,d,1/d,plx,ep,K))
