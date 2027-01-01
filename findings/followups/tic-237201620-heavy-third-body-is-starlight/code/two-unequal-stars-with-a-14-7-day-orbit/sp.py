"""Gaia DR4 single spectra (reader first written for HD 44596) on one grid, and a two-star separation: each star has one fixed spectrum and moves on the pulse orbit."""
import csv,glob,numpy as np
C=299792.458;ST=6.;G=np.arange(np.log(8475.),np.log(8690.),ST/C)
def load():
    V={r['transit_id']:r for r in csv.DictReader(open('d/rvs1.csv'))};O=[]
    for f in sorted(glob.glob('d/sp/*.csv')):
        R=[r for r in csv.DictReader(open(f)) if r['flux'] and r['flux_error']];k=R[0]['transit_id'];v=V[k];w=np.array([float(r['wavelength'])*10 for r in R]);y=np.array([float(r['flux']) for r in R]);e=np.array([float(r['flux_error']) for r in R])
        rv=float(v['radial_velocity']) if v['radial_velocity'] else np.nan;O.append((float(v['obs_time_rv'])-1802.5-936.875,rv,float(v['radial_velocity_error'] or 'nan'),v['rv_validity_flag'],w,y,e,float(v['rad_vel_bary_corr'] or 0)))
    return sorted(O,key=lambda q:q[0])
def kep(t,P,e,w,Tp,K):
    M=2*np.pi*(((t-Tp)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return K*(np.cos(nu+w)+e*np.cos(w))
if __name__=='__main__':
    O=load();print(len(O),[(round(o[0]),round(o[1],1),round(o[2],1),o[3],len(o[4]),round(float(np.median(o[5])),3),round(float(np.median(o[6])),3),round(o[7],2)) for o in O])
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    plt.figure(figsize=(13,5));S=np.array([np.interp(G,np.log(o[4])-(o[1] if np.isfinite(o[1]) else 33)/C,o[5]) for o in O]);plt.plot(np.exp(G),np.median(S,0),lw=.8);plt.savefig('sp.png',dpi=60)
