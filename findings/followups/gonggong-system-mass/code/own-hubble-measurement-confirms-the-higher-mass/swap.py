"""Which 2017 place makes the paper's mass low? Paper places (errors at least 7 mas), one swapped for mine at a time; and my places from the paper's filters only."""
import sys; from checks import *
if __name__=='__main__':
    F=rows('F606W/F814W only'); W=rows('F350LP only')
    J=[('paper, all four',KissL)]+[('paper, mine on '+A[i][0],[A[i] if x[0]==A[i][0] else x for x in KissL]) for i in range(4)]+[('mine 2017, all filters',OLD+A[:4]),('mine 2017, F606W/F814W only',OLD+F[:4]),('mine 2017, F350LP only',OLD+W[:4]),('mine all years, F606W/F814W only',OLD+F),('mine all years, F350LP only',OLD+W)]
    with open('swap.csv','w') as o:
        o.write('data,mass,err,chi2,dof\n')
        for t,r in J: s=best(r)[0]; print(t,'mass %.2f +- %.2f chi2 %.1f for %d'%(s['M'],s['eM'],s['chi2'],2*len(r)-7)); o.write(f"{t},{s['M']:.3f},{s['eM']:.3f},{s['chi2']:.1f},{2*len(r)-7}\n")
    for k in range(4): a,b=np.array(KissL[2+k][1:3]),np.array(A[k][1:3]); print(A[k][0],'paper minus mine',np.round(a-b,0),'distance',round(np.hypot(*a)),round(np.hypot(*b)))
