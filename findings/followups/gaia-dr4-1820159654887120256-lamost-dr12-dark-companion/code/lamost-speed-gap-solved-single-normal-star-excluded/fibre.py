"""LAMOST night speed of the target, after the plate's own error (which runs with fibre number) is taken out. Error = how well the same recipe predicts every other star."""
import csv,numpy as np
R=list(csv.DictReader(open('plate.csv')));A=np.array([[float(r[k]) for k in('fiber','gaia_v','gaia_e','teff','pipe_v','blue','red','ir','mg')] for r in R]);me=A[:,0]==178
q=~me&(A[:,2]<3)&(A[:,3]>3800)&(A[:,3]<5200);B=A[q];f=B[:,0];T=A[me][0];mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
def near(f0,x,h=25,skip=None):
    w=np.exp(-.5*((f-f0)/h)**2)
    if skip is not None:w[skip]=0
    o=np.argsort(x);c=np.cumsum(w[o]);return x[o][np.searchsorted(c,c[-1]/2)]
for n,j,s in(('LAMOST pipeline',4,1),('my blue',5,1),('my magnesium',8,1),('my red',6,1),('my infrared',7,1)):
    x=B[:,j]-B[:,1]                                   # measured minus Gaia
    for h in(1e4,25,12):
        v=T[j]-near(178,x,h);e=np.array([x[i]-near(f[i],x,h,i) for i in range(len(x))]);print('%-16s %s: target %.1f, other stars come out right within %.1f (68%%: %.1f); in units of that: off from -19.8 by %.1f'%(n,'whole plate     ' if h>999 else 'fibres within %3d'%h,v,mad(e),np.percentile(abs(e),68),(v+19.8)/np.percentile(abs(e),68)))
w=csv.writer(open('c_plate.csv','w'));w.writerow(['fibre','low']);w.writerows([[int(a[0]),round(a[4]-a[1],2)] for a in B])
