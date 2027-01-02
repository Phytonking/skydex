"""The finding's own three-body formulas (its fit program, unchanged), run in plain Python, with its published posterior draws: depths and times at any date."""
import sys,types,csv,numpy as np
n=types.ModuleType('numba');n.njit=lambda f=None,**k:f if f else (lambda g:g);sys.modules['numba']=n;sys.path.insert(0,'entry')
import importlib,pandas as pd
F=importlib.import_module('tic152825734_fit_triple')
D=pd.read_csv('entry/tic152825734_posterior_draws.csv');X=D[list(F.NAMES)].to_numpy();PIN,TREF=1.084204,3234.0
def at(i,t):
    """delay (days), depth of both eclipses, cos tilt at times t for draw i"""
    l,d,c=F.delays(np.asarray(t,float),X[i],PIN,TREF);z=np.zeros(len(c),bool);return l+d,F.depth_model(c,z,X[i],PIN),F.depth_model(c,~z,X[i],PIN),c
if __name__=='__main__':
    T=np.array([-1000,-3500,-700,0,500,1000,1338,2073,3167,3900,4230.]);R=np.array([np.array(at(i,T)[1:3]) for i in range(0,len(X),8)])
    for j,t in enumerate(T):print('BTJD %6d (%.1f) depth A %.4f (%.4f to %.4f) B %.4f (%.4f to %.4f)'%(t,2014.94+t/365.25,*np.percentile(R[:,0,j],[50,16,84]),*np.percentile(R[:,1,j],[50,16,84])))
