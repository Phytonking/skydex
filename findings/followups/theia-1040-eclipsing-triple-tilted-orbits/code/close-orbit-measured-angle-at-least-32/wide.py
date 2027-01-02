"""Does the speed of the whole pair follow the 342-day orbit? One number w = swing seen / swing expected at a tilt of 155 degrees; the sign tells on which side the pair moves away."""
from spec import *
import astro
x=astro.best(np.radians(155))[1];Pw,e,Tp,a,w,O=x;au=a/1.55*149597870.7;n=2*np.pi/Pw/86400
def zv(tt,h=.5):
    f=lambda q:(lambda X,Z:X*np.sin(w)+Z*np.cos(w))(*astro.kep(q+1802.5,Pw,e,Tp));return au*(f(tt+h)-f(tt-h))/(2*h*86400)
def fit(W,wt=None,free=(1,1,1)):
    f=lambda p:-gain(TB,p[1]-p[0]*np.sin(AN)+p[2]*W,wt)[0];r=minimize(f,[75,-40,0.],method='Nelder-Mead',options=dict(initial_simplex=[[75,-40,0],[80,-40,0],[75,-35,0],[75,-40,1.]]));return r.x,-r.fun
if __name__=='__main__':
    TB=tab('F9',30);full=zv(t)          # km/s for sin(tilt)=1
    print('full swing of the pair if edge-on: %.1f km/s; at 155 deg %.1f'%(np.abs(full).max(),np.abs(full).max()*np.sin(np.radians(155))))
    q,c=fit(full);z=fit(0*full)[1];rng=np.random.default_rng(1);B=[]
    for _ in range(300):B.append(fit(full,np.bincount(rng.integers(len(t),size=len(t)),minlength=len(t)))[0])
    B=np.array(B);print('K %.1f mean speed %.1f; sin(tilt) from the speeds %.2f, redrawn dates %.2f to %.2f (68%%), %.2f to %.2f (95%%); gain in chi-squared %.1f'%(*q,*np.percentile(B[:,2],[16,84,2.5,97.5]),c-z));print('K redrawn %.1f +- %.1f'%(np.median(B[:,0]),B[:,0].std()))
    sh=[fit(rng.permutation(full))[1]-z for _ in range(200)];print('shuffled orbit speeds: gain median %.1f, 95%% %.1f, highest %.1f'%(np.median(sh),np.percentile(sh,95),max(sh)))
