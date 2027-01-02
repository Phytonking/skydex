"""Gaia's own brightness passes of V2896 Cyg, folded on the TESS clock."""
import csv,numpy as np
P,T0=1.7065734,1683.68896
def load(b='g'):
    o=[]
    for r in csv.DictReader(open('d/ph_2059027048526862208')):
        try:o.append((float(r[b+'_obs_time'])-1802.5,float(r[b+'_flux']),float(r[b+'_flux_error'])))
        except ValueError:pass
    return np.array(sorted(o))
if __name__=='__main__':
    print(open('d/ph_2059027048526862208').readline()[:900])
    g=load();h=((g[:,0]-T0)/P+.25)%1-.25;f=g[:,1]/np.percentile(g[:,1],70);print(len(g),g[0,0],g[-1,0])
    for i in np.argsort(h):print('%7.3f  %8.2f  %.4f +- %.4f'%(h[i],g[i,0],-2.5*np.log10(f[i]),1.086*g[i,2]/g[i,1]))
