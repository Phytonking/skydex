"""Eclipse of two equal spheres (sum of radii 0.157 of the distance, the finding's value), limb darkening 0.4: light lost (share of the pair) against hours from the middle, for each tilt."""
import numpy as np
P=9.7109;RS=.157;I=np.round(np.arange(80.5,90.01,.25),2);G=np.arange(-.5,.5001,.01);NR=60;rr=(np.arange(NR)+.5)/NR;u=.4
W=(1-u*(1-np.sqrt(1-rr**2)))*rr;W/=W.sum()
def lost(d):
    x=np.maximum(np.abs(d)[:,None]/(RS/2),1e-9);c=(x**2+rr**2-1)/(2*x*rr);return .5*(np.arccos(np.clip(c,-1,1))/np.pi*W).sum(1)
T=np.array([lost(np.sqrt(np.sin(2*np.pi*G/P)**2+(np.cos(np.radians(i))*np.cos(2*np.pi*G/P))**2)) for i in I])
MID=T[:,len(G)//2]
def L(k,x):return np.interp(x,G,T[k],0,0)
EA=lambda t:(t-2826.13671)/9.710199;EB=lambda t:(t-2830.60031)/9.711649
def dt(t):a,b=EA(t),EB(t);return (a-np.round(a))*9.710199,(b-np.round(b))*9.711649
