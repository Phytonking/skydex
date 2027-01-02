"""Rate of the tilt in TESS, when eclipses were total or absent if the rate stayed the same, and the eclipse length."""
from tilt import *
if __name__=='__main__':
    D=data();yr=np.array([2019.5+(d['t']-1666)/365.25 for d in D])
    for a,c,p in pickle.load(open('tilt.pkl','rb')):
        if a[0]=='tilt' or a[0]=='both':
            i=p[11:19];k=np.polyfit(yr-2022,i,1);j=[np.polyfit(np.delete(yr,q)-2022,np.delete(i,q),1)[0] for q in range(8)];z=np.sqrt(7/8*np.sum((np.array(j)-np.mean(j))**2));print(a,'%.3f +- %.3f deg/yr, tilt in 2022.0 %.2f, scatter %.2f'%(k[0],z,k[1],(i-np.polyval(k,yr-2022)).std(ddof=2)))
            if a==('tilt',1,.3,2.5,None):K=k;PP=p;open('c_tess.csv','w').write('y,i\n'+''.join('%.3f,%.3f\n'%v for v in zip(yr,i)))
    r1,r2,J=PP[:3];lim=np.degrees(np.arccos(r1+r2));print('no eclipses at all below a tilt of %.1f deg; at the present rate reached in %.0f'%(lim,2022+(lim-K[1])/K[0]))
    for i,y in((PP[11:13].mean(),2019.6),(PP[16:19].mean(),2024.5)):
        c=curve(r1,r2,J,i,.3,1e-6);w=np.arcsin(np.sqrt(((r1+r2)**2-np.cos(np.radians(i))**2)/np.sin(np.radians(i))**2))/np.pi;h=c[abs(GR)<.25];print('%.1f: tilt %.2f, whole eclipse %.3f h, width at half depth %.3f h'%(y,i,w*1.7065734*24,(h<(1+h.min())/2).sum()*(GR[1]-GR[0])*1.7065734*24))
    l=PP[19];print('deepest main eclipse with a tilt of 90 deg and the same extra light: %.2f mag'%(-2.5*np.log10(1-(1-curve(r1,r2,J,90,.3,1e-6).min())*(1-l))))
    for y in(1950,1984,1999,2014.9):
        i=np.polyval(K,y-2022);i=min(i,180-i);print('straight line back to %.0f: tilt %.1f from the line of sight, main eclipse %.2f mag'%(y,i,-2.5*np.log10(1-(1-curve(r1,r2,J,i,.3,1e-6).min())*(1-l))))
    g=(82.39,-.295);open('c_gaia.csv','w').write('y,i\n'+''.join('%.2f,%.3f\n'%(y,g[0]+g[1]*(y-2017.674)) for y in(2014.9,2017,2020.1)))
