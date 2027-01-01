"""Giant masses. Route 1: numax+Dnu+Teff, scale factor set by the controls' model masses. Route 2: numax + radius (parallax, K, V-K) + Teff. Controls also give the parallax offset."""
import csv,numpy as np
rd=lambda f:list(csv.DictReader(open(f)))
N={r['tic']:r for r in rd('numax.csv')};D={r['tic']:r for r in rd('dnu.csv')};T={r['ID']:r for r in rd('tic.csv')};C={r['tic']:r for r in rd('controls.csv')};S={r['source_id']:r for r in rd('d/src.csv')}
ID={'A':'4677064873898524800','B':'5478052665165275776','C':'5286476512216959232','D':'6362128458495488512','E':'5468674518174169984'}
GAL={'A':(4979,.038),'B':(4852,.069),'C':(4581,.077),'D':(4606,.138),'E':(4822,.093)}
g=rd('d/gctl.csv');G={}
for t,c in C.items():
    i=min(g,key=lambda r:abs(float(r['ra'])-float(c['ra']))*.4+abs(float(r['dec'])-float(c['dec'])));assert abs(float(i['phot_g_mean_mag'])-float(c['G']))<.05,t;G[t]=i
def theta(gm,x,K,E):
    V=gm+.02704-.01424*x+.2156*x*x-.01426*x**3;V0=V-3.1*E;K0=K-.35*E;return 10**((1.330*((V0-K0)-2.405)+5.869-V0)/5),V
def ramp(t,r,Te,E):return theta(float(r['phot_g_mean_mag']),float(r['bp_rp']),float(T[t]['Kmag']),E)
def raw(nu,dn,Te):return (nu/3090)**3*(dn/135.1)**-4*(Te/5777)**1.5,(nu/3090)*(dn/135.1)**-2*(Te/5777)**.5
print('controls: TIC numax dnu | M raw, M published, ratio | R seismic(raw) | needed offset');q=[]
for t,c in C.items():
    nu,dn=float(N[t]['numax']),float(D[t]['dnu']);r=G[t];Te=float(r['teff'])-TO if (TO:=90) else 0;M,R=raw(nu,dn,Te);E=float(T[t]['ebv']);th,V=ramp(t,r,Te,E);ok=abs(dn/float(c['dnu_M21'])-1)<.035
    q.append([nu,M,float(c['mass_M21']),R,th,float(r['parallax']),ok,nu/float(c['numax_M21']),dn/float(c['dnu_M21'])]);print(t,nu,dn,'| %.2f %.2f %.3f | %.2f | V %.2f (TIC %s) Teff %.0f'%(M,float(c['mass_M21']),float(c['mass_M21'])/M,R,V,T[t]['Vmag'],Te),'' if ok else 'dnu differs')
q=np.array(q,float);ok=q[:,6]>0;rat=q[ok,2]/q[ok,1];mad=lambda x:1.4826*np.median(abs(x-np.median(x)));fM=np.median(rat);print('numax ratio %.3f scatter %.3f; dnu ratio %.3f scatter %.3f; used %d; M factor %.3f scatter %.3f'%(np.median(q[:,7]),mad(q[:,7]),np.median(q[:,8]),mad(q[:,8]),ok.sum(),fM,mad(rat)))
R=q[:,3]*fM**.5;pn=107.5*q[:,4]/R;off=pn-q[:,5];print('offset needed (mas):',np.round(off,3));rng=np.random.default_rng(1);b=[np.median(rng.choice(off[ok],ok.sum())) for _ in range(4000)];print('median offset %.3f +- %.3f mas'%(np.median(off[ok]),np.std(b)))
# route 2 for controls with offset 0, .053
for z in(0,.033,.053):
    m=q[:,0]/3090*(107.5*q[:,4]/(q[:,5]+z))**2*((np.array([float(G[t]['teff'])-90 for t in C]))/5777)**.5;x=m/q[:,2];print('route 2 / published mass with offset',z,': median %.3f scatter %.3f'%(np.median(x[ok]),mad(x[ok])))
w=csv.writer(open('mass.csv','w'));w.writerow('star,numax,dnu,mass_dnu,err,mass_radius_offset0.053,err,mass_radius_no_offset,radius,parallax_needed'.split(','))
for k,i in ID.items():
    t={'A':'38843858','B':'150247346','C':'167525114','D':'401623248','E':'193159062'}[k];r=S[i];Te,E=GAL[k];nu,en=float(N[t]['numax']),max(float(N[t]['err']),.02*float(N[t]['numax']));dn=float(D[t]['dnu']);th,V=ramp(t,r,Te,E);p=float(r['parallax'])
    M,R=raw(nu,dn,Te);M*=fM;R*=fM**.5;eM=M*np.hypot(3*en/nu,np.hypot(4*.008,np.hypot(.02*1.5,.05)))
    R2=[107.5*th/(p+z) for z in(0,.033,.053)];m2=[nu/3090*x*x*(Te/5777)**.5 for x in R2];e2=m2[2]*np.hypot(en/nu,2*np.hypot(.02,np.hypot(.01,float(r['parallax_error']))/(p+.053)))
    print(k,'numax %.1f+-%.1f dnu %.3f | M(dnu) %.2f+-%.2f R %.2f | R(plx) %s M(radius) %s +-%.2f | parallax wanted %.3f, Gaia %.3f'%(nu,en,dn,M,eM,R,np.round(R2,2),np.round(m2,2),e2,107.5*th/R,p),'V %.2f TIC %s'%(V,T[t]['Vmag']));w.writerow([k,nu,dn,round(M,3),round(eM,3),round(m2[2],3),round(e2,3),round(m2[0],3),round(R2[2],2),round(107.5*th/R,3)])
