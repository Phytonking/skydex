"""Same telescope, one spin (6.0 h) later: how much does B's brightness change between two passes? The dip pass against all others."""
from pas import *
T=table();o=[]
n=len(T['t'])
for i in range(n):
    for j in range(n):
        for k in(1,2,3,4):
            if abs((T['t'][j]-T['t'][i])*24-6.0014*k)<.06:
                o.append((i,j,k))
def show(i,j,k):return '%8.2f -> +%d spins | angle %.1f -> %.1f | flux %.4f -> %.4f | change %+.4f +- %.4f | flags %d %d | h %.2f -> %.2f'%(T['t'][i]-2457000,k,T['psi'][i],T['psi'][j],T['f'][i],T['f'][j],T['f'][j]/T['f'][i]-1,np.hypot(T['e'][i],T['e'][j]),T['fl'][i],T['fl'][j],T['h'][i],T['h'][j])
for x in o:print(show(*x),'<<<' if min(abs(T['h'][x[0]]),abs(T['h'][x[1]]))<.5 else '')
