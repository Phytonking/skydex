"""Are odd and even dips equally deep? Dips one by one from the pixels; odds from mixing the labels inside each quarter. The same from the entry's light curve."""
import glob,sys,numpy as np,place;from multiprocessing import Pool
def go(a):
    D,rad,hd=a;r=place.quarter((D,0,rad,hd));s=r['S'][:,0];C=r['Ci']/r['n'];v=(r['all']@C@s)/(s@C@s);N=(r['N']@C@s)/(s@C@s);return r['q'],r['k'],v,N,s@C@s,r['c'][0]
def test(R,nm,M=20000):
    sg=[1.48*np.median(abs(r[3]-np.median(r[3]))) for r in R];tl=np.average([r[5] for r in R]);k=np.concatenate([r[1] for r in R]).astype(int);v=np.concatenate([r[2] for r in R])/tl*1e6;e=np.concatenate([np.full(len(r[1]),s) for r,s in zip(R,sg)])/tl*1e6;q=np.concatenate([np.full(len(r[1]),r[0]) for r in R]);return stat(k,v,e,q,nm,M)
def stat(k,v,e,q,nm,M=20000):
    w=e**-2.;o=k%2==1;f=lambda o:(w*v)[~o].sum()/w[~o].sum()-(w*v)[o].sum()/w[o].sum();d=f(o);rng=np.random.default_rng(3);g=[np.where(q==x)[0] for x in np.unique(q)];z=[]
    for _ in range(M):
        p=o.copy()
        for i in g:p[i]=p[i[rng.permutation(len(i))]]
        z.append(f(p))
    z=np.array(z);md=np.median(v[~o])-np.median(v[o]);print('%-40s even %4.0f odd %4.0f ppm, difference %+4.0f +- %3.0f (%.1f sigma), chance of a difference this big %.1f%%; medians differ by %+.0f'%(nm,(w*v)[~o].sum()/w[~o].sum(),(w*v)[o].sum()/w[o].sum(),d,z.std(),abs(d)/z.std(),100*(abs(z)>=abs(d)).mean(),md),flush=True);return k,v,e,q
if __name__=='__main__':
    DD=sorted({f.split('_')[-1][:-4] for f in glob.glob('d/k/*.npz')});V=[(4.3,.065),(3.3,.065),(5.3,.065),(4.3,.05)]
    with Pool(9) as p:A=p.map(go,[(D,*v) for v in V for D in DD],chunksize=1)
    for i,v in enumerate(V):
        R=A[i*17:i*17+17];K=test(R,'pixels, radius %.1f, half length %.3f d'%v,20000 if i==0 else 4000)
        if i==0:
            k,x,e,q=K
            for nm,m in(('first half of the mission',q<=8),('second half',q>8)):stat(k[m],x[m],e[m],q[m],'  '+nm,4000)
            for s in range(4):m=q%4==s;stat(k[m],x[m],e[m],q[m],'  detector place %d'%s,4000)
            c=abs(x-np.median(x))<2.5*1.48*np.median(abs(x-np.median(x)));stat(k[c],x[c],e[c],q[c],'  without the %d most extreme dips'%(~c).sum(),4000);np.savetxt('dips.csv',np.c_[k,q,x,e],fmt='%d,%d,%.0f,%.0f',header='dip number,quarter,loss ppm,error ppm',comments='')
    D=np.concatenate([np.genfromtxt(f'd/light_curve_{i}.csv',delimiter=',',names=True) for i in(1,2,3,4)]);t,y,Q=D['bjd_tdb_minus_2454833'],D['relative_flux'],D['quarter'];o=[]
    for k in range(-140,125):
        c=place.T0+k*place.P;u,w=np.searchsorted(t,(c-.46,c+.46));h,f=t[u:w]-c,y[u:w];i=abs(h)<.065;x=abs(h)>.1
        if i.sum()<3 or min((x&(h<0)).sum(),(x&(h>0)).sum())<6:continue
        p=np.polyfit(h[x],f[x],1);r=f[x]-np.polyval(p,h[x]);o.append((k,(np.polyval(p,h[i])-f[i]).mean()*1e6,1e6*r.std()/i.sum()**.5,Q[u:w][i][0]))
    o=np.array(o);stat(o[:,0].astype(int),o[:,1],np.full(len(o),np.median(o[:,2])),o[:,3],"the entry's own light curve")
