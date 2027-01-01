"""Chart: speed of Ba in each single spectrum (the other two stars held at the fit), against the eclipse phase; faint Bb in groups."""
from bctest import *
c,a=solve(vel(x0),T);V=vel(x0);o=[]
def shift(k,g,H):
    c2=[]
    for h in H:
        z=0
        for j in g:
            lw,W,Q,q=D[j];u=sum(a[m]*np.interp(lw-(V[m][j]+(h if m==k else 0))/C,*T[m]) for m in range(3))*W;u=q-u+Q@(Q.T@u);z+=u@u
        c2.append(z/SC)
    c2=np.array(c2);w=np.exp(-.5*(c2-c2.min()));m=w@H/w.sum();return m,np.sqrt(w@(H-m)**2/w.sum())
S=np.sin(2*np.pi*phi);H=np.arange(-60,61,1.);r=np.array([shift(0,[j],H) for j in range(len(D))]);rc=np.array([shift(2,[j],H) for j in range(len(D))])
print('Ba shift from orbit: pulls %.2f median error %.1f'%(np.std(r[:,0]/r[:,1]),np.median(r[:,1])));print('C shift from constant speed + scan shift: pulls %.2f median error %.1f'%(np.std(rc[:,0]/rc[:,1]),np.median(rc[:,1])))
sv=lambda n,X:np.savetxt(n,X,delimiter=',',fmt='%.3f',header='phase,km_s',comments='')
sv('Ba.csv',np.c_[phi,x0[2]-x0[0]*S+r[:,0]]);f=np.linspace(0,1,81);sv('Ba_line.csv',np.c_[f,x0[2]-x0[0]*np.sin(2*np.pi*f)]);sv('Bb_line.csv',np.c_[f,x0[2]+x0[1]*np.sin(2*np.pi*f)]);sv('C.csv',np.c_[phi,x0[3]+rc[:,0]])
