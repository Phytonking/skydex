"""Nearby eclipsing stars, same sectors, same steps (aperture of 1.8 pixels): do their eclipse times show the same pattern? Clock from the same TESS times."""
import csv,os,sys,subprocess,glob,numpy as np
from multiprocessing import Pool
import lc
SS=[19,44,45,59,71,72];IDS=['3451008318282187904','3450999595205101824','3451268357079513216','3454307613377907968','3451040444635466496']
ST={r['source_id']:r for r in csv.DictReader(open('ebs.csv'))}
def get(a):
    i,s=a;r=ST[i];o=f'd/c{i[:9]}/tc/{s}';os.makedirs(o,exist_ok=True)
    if not glob.glob(o+'/*.fits'):
        subprocess.run(['curl','-sL','-m','100',f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={r['ra']}&dec={r['dec']}&x=11&y=11&sector={s}",'-o',o+'.zip']);subprocess.run([sys.executable,'-m','zipfile','-e',o+'.zip',o],capture_output=True)
def star(i):
    r=ST[i];here=os.getcwd();lc.P=1/float(r['frequency']);lc.T0=float(r['reference_time'])-1802.5;lc.RA,lc.DE=float(r['ra']),float(r['dec']);P=lc.P;L=[]
    os.chdir(f'd/c{i[:9]}');os.path.exists('d') or os.symlink('.','d')
    try:
        for s in SS:
            try:L.append((s,lc.work((s,1.8))))
            except Exception as e:print(i,s,'no data',repr(e)[:60])
    finally:os.chdir(here)
    from scipy.optimize import least_squares
    # one shape: folded curve of the sector with most eclipses, slid in phase
    ref=[x for x in L if x[0]==59];ref=ref[0][1] if ref else L[-1][1];g=np.linspace(0,1,lc.NB+1);T=ref[7];T=np.r_[T,T[0]];o=[]
    for s,(s_,rad,t,ph,y,sd,dt,_) in L:
        E=np.floor((t-lc.T0)/P);n=max(1,int(round(dt/P*lc.NB)));c=[]
        TT=np.convolve(np.r_[T[-31:-1],T,T[1:31]],np.ones(n|1)/(n|1),'same')[30:-30] if dt>.005 else T
        B=(t//(2*P if P>1.5 else 3*P)).astype(int)
        for e in np.unique(B):
            q=B==e
            if q.sum()<.6*(2*P if P>1.5 else 3*P)/dt:continue
            f=lambda z:y[q]-(z[1]+z[2]*np.interp((ph[q]-z[0]/1440/P)%1,g,TT));w=[least_squares(f,[x0,0,1.],loss='soft_l1',f_scale=2*sd) for x0 in(-10,0,10)];c.append(min(w,key=lambda r:r.cost).x[0])
        c=np.array(c);o.append((s,t.mean(),np.median(c),max(c.std(ddof=1)/np.sqrt(len(c)),.05) if len(c)>1 else 9,len(c)))
    return i,P,o
if __name__=='__main__':
    with Pool(6) as p:p.map(get,[(i,s) for i in IDS for s in SS],1)
    with Pool(5) as p:
        for i,P,o in p.imap(star,IDS,1):
            o=[x for x in o if x[4]>1];a=np.array([x[1:4] for x in o]);e=np.hypot(a[:,2],.3);B=np.c_[np.ones(len(a)),a[:,0]/1000]/e[:,None];c=np.linalg.lstsq(B,a[:,1]/e,rcond=None)[0];r=a[:,1]-(B*e[:,None])@c;print(i,'P %.5f'%P,'G',ST[i]['phot_g_mean_mag'],'minutes off a steady clock:',[(x[0],round(float(v),2),'+-%.2f'%x[3]) for x,v in zip(o,r)],'chi2 %.1f for %d'%(((r/e)**2).sum(),len(r)-2),flush=True)
