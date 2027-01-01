"""Gaia alone: blind period search for each star; depth at other phases; clock offsets; the target's own flicker"""
import sys,numpy as np,gaia as G
from multiprocessing import Pool
def clean(i):
    t,f,e,m=G.load(i); s=1.4826*np.median(np.abs(f-np.median(f))); k=f<1+5*s; return t[k],f[k],np.sqrt(e[k]**2+max(s**2-np.median(e)**2,(.3*s)**2))
def blind(a):
    k,nm=a; c=G.S[k]; t,f,e=clean(c['star'][nm]); nu=np.arange(1/12,1/1.05,c['dur']*.12/ (t[-1]-t[0])/1.0); P=1/nu; o=G.bls(t,f,e,P,c['dur']*.75); j=o.argmax(); near=lambda P0:o[np.abs(1/P-1/P0)<2e-4].max(); m=np.abs(nu-nu[j])>3e-4; return k,nm,P[j],o[j],o[m].max(),P[m][o[m].argmax()],near(c['P']),len(P)
def phases(a):
    k,nm=a; c=G.S[k]; t,f,e,m=G.load(c['star'][nm]); o=[]
    for x in np.arange(.08,.93,.01):
        if (G.trap(t,c['P'],c['T']+x*c['P'],c['dur'],c['ing'])>.9).sum()<3: continue
        d=G.depth(t,f,e,c['P'],c['T']+x*c['P'],c['dur'],c['ing'],c['T'])
        if d[2]>=3: o.append((x,d[0]/d[1],d[0]))
    return k,nm,np.array(o)
def clock(a):
    k,nm=a; c=G.S[k]; t,f,e,m=G.load(c['star'][nm]); x=np.arange(-.06,.0601,.004); return k,nm,[(round(v,3),round(100*G.depth(t,f,e,c['P'],c['T']+v,c['dur'],c['ing'],c['T']+c['P']/2)[0],1)) for v in x[::3]]
def flicker(a):
    k,nm=a; c=G.S[k]; t,f,e=clean(c['star'][nm]); o=G.trap(t,c['P'],c['T'],c['dur'],c['ing'])==0; t,f=t[o],f[o]-np.mean(f[o]); nu=np.arange(.02,2,1/(t[-1]-t[0])/5)
    def pw(y): A=np.exp(-2j*np.pi*nu[:,None]*t); return np.abs(A@y)**2*2/len(y)/np.sum(y*y)
    p=pw(f); r=np.random.default_rng(1); z=[pw(r.permutation(f)).max() for _ in range(60)]; j=p.argmax(); return k,nm,100*f.std(),1/nu[j],p[j],max(z)
if __name__=='__main__':
    J=[(k,n) for k in 'ab' for n in G.S[k]['star']]
    with Pool(9) as p:
        for r in p.map(blind,J,chunksize=1): print('blind, Gaia only: field %s %-10s best period %.5f d strength %.1f; next best elsewhere %.1f at %.4f; at the TESS period %.1f (%d periods)'%r)
        for k,n,o in p.map(phases,J,chunksize=1):
            if len(o): j=np.argmax(o[:,1]); i=np.argmin(np.abs(o[:,0]-.5)); print('other phases: field %s %-10s strongest %.1f sigma (%.2f %%) at phase %.2f; at half %.1f sigma'%(k,n,o[j,1],100*o[j,2],o[j,0],o[i,1]))
        print(p.map(clock,[('a','west'),('b','northeast')]))
        for r in p.map(flicker,[('a','target'),('b','target'),('a','west'),('b','northeast')]): print('waves: field %s %-10s scatter %.2f %%, best period %.3f d holds %.2f of the scatter; shuffled dates reach %.2f'%r)
