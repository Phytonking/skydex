import sys,csv,math,numpy as np; I='5221093125556586752'; sys.argv=['o',I,'dark','1']; sys.path[:0]=['lib','wob','hvy']; import o as Q; O=Q.O; rv=Q.rv
A=np.load(f'wob/o_{I}_dark.npy'); S=np.load(f'wob/o_{I}_star.npy')
def orb(P,e,T,i,K,g,t,d,s):
    M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T-2017.5)]); B,G,AA,F=Q.N.rob(M,d['y'],s)[0][-4:]; w=(math.atan2(B-F,AA+G)+math.atan2(-B-F,AA-G))/2; out=[]
    for W in(w,w+math.pi):
        E=O.kepler(2*np.pi*(((t-(T-2017.5))/P)%1),e); nu=2*np.arctan2(math.sqrt(1+e)*np.sin(E/2),math.sqrt(1-e)*np.cos(E/2)); out.append(g+K*(np.cos(nu+W)+e*math.cos(W)))
    return out
b=A[A[:,0].argmax()]; v=min(orb(b[1],b[2],b[3],b[5],b[7],b[8],rv[:,0],Q.d,Q.s),key=lambda v:np.sum(((rv[:,1]-v)/rv[:,2])**2)); print('chi2',np.sum(((rv[:,1]-v)/rv[:,2])**2),b[1],b[4])
gal=np.argmin(abs(rv[:,1]-7.878)+abs(rv[:,0]-(2018.972-2017.5))*10); w=csv.writer(open('wob/chart2.csv','w')); w.writerow(['group','year','velocity_km_s'])
for k in range(len(rv)): w.writerow(['GALAH' if k==gal else 'Gaia visits',round(rv[k,0]+2017.5,3),round(rv[k,1],2)])
for k in np.argsort(rv[:,0]): w.writerow(['Orbit model',round(rv[k,0]+2017.5,3),round(float(v[k]),2)])
