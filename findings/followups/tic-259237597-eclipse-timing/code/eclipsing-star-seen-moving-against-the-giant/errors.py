"""Errors from redrawn dates; other templates; halves."""
from fit import *
if __name__=='__main__':
    with Pool(9) as p:
        B=p.map(boot,[(i,'F5',25,None) for i in range(120)],1)
        Q=p.map(boot,[(0,n,b,np.arange(len(D))) for n in('F2','F4','F5','F7','G2') for b in(10,25,45)]+[(0,'F5',25,np.where([V[x]['outlier_status']=='0' for x in t])[0]),(0,'F5',25,np.where(t<800)[0]),(0,'F5',25,np.where(t>=800)[0])],1)
    X=np.array([np.r_[b[1],b[2]] for b in B]);print('redrawn dates (120): KA %.1f +- %.1f  KP %.1f +- %.1f  phase %.3f +- %.3f  systemic %.1f +- %.1f  light %.3f +- %.3f'%tuple(np.r_[np.array([[X[:,0].mean(),X[:,0].std()],[X[:,1].mean(),X[:,1].std()],[X[:,2].mean()/100,X[:,2].std()/100],[G0+X[:,3].mean(),X[:,3].std()],[X[:,4].mean(),X[:,4].std()]]).ravel()]));print('   KP 2.5,16,50,84,97.5%%: %s ; KP<=0 in %d'%(np.percentile(X[:,1],[2.5,16,50,84,97.5]).round(1),(X[:,1]<=0).sum()));np.save('boot.npy',X)
    for a,r in zip([(n,b) for n in('F2','F4','F5','F7','G2') for b in(10,25,45)]+['clean speed flag','first half','second half'],Q):print('  ',a,'gain %.0f KA %.1f KP %.1f phase %.3f systemic %.1f light %.3f'%(r[0],r[1][0],r[1][1],r[1][2]/100,G0+r[1][3],r[2]))
