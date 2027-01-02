"""The two first dips of sector 97 and the one of sector 108 that the fit leaves out: brightness, sky light, and other apertures."""
import numpy as np
from dips import lc
P,T=15.478627,3051.3334
for s,N in((97,(117,118)),(108,(141,))):
    for r in(1.5,2.1,3):
        t,f,b=lc(s,r)
        for j in N:
            x=t-T-(j-60)*P;print('S%d turn %d aperture %.1f:'%(s,j,r),' '.join('%+.2f:%.4f/%d'%(a,f[abs(x-a)<.025].mean(),b[abs(x-a)<.025].mean()) for a in np.arange(-.4,.61,.05) if (abs(x-a)<.025).sum()>4))
    print('usual sky light S%d: %d; sector runs %.2f to %.2f'%(s,np.median(b),t[0],t[-1]))
