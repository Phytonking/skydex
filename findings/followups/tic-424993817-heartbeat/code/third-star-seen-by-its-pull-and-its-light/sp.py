"""Gaia DR4 single spectra of TYC 5927-537-1 (69 visits: 35 with two speeds listed, 34 with one), dates from both speed tables."""
import csv,glob,numpy as np
C=299792.458
def load():
    V={}
    for f in('d/rvs1.csv','d/rvs2.csv'):
        for r in csv.DictReader(open(f)):V[r['transit_id']]=(float(r['obs_time_rv']),f[-5])
    O=[];miss=0
    for f in sorted(glob.glob('d/sp/*.csv')):
        R=[r for r in csv.DictReader(open(f)) if r['flux'] and r['flux_error']];k=R[0]['transit_id']
        if k not in V:miss+=1;continue
        O.append((V[k][0]-1802.5-936.875,0.,0.,V[k][1],np.array([float(r['wavelength'])*10 for r in R]),np.array([float(r['flux']) for r in R]),np.array([float(r['flux_error']) for r in R]),0.))
    if miss:print('no date for',miss)
    return sorted(O,key=lambda q:q[0])
def kep(t,P,e,w,Tp,K):
    M=2*np.pi*(((t-Tp)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return K*(np.cos(nu+w)+e*np.cos(w))
