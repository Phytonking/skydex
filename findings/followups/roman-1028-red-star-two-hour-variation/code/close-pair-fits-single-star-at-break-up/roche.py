"""Minimal Roche-geometry light curve of a circular binary (tidal distortion, gravity and limb darkening,
eclipses of one star by the other approximated as a sphere of equal volume). Units: separation a = 1."""
import numpy as np
def star_surface(q, rpole_guess, n_th=40, n_ph=80, fill=None, r_side=None):
    """Surface of star 1 at origin, companion of mass ratio q=M2/M1 at x=1, synchronous rotation.
    The surface is the equipotential passing through the point r_side on the +y axis."""
    th=(np.arange(n_th)+0.5)/n_th*np.pi; ph=(np.arange(n_ph)+0.5)/n_ph*2*np.pi
    TH,PH=np.meshgrid(th,ph,indexing='ij'); lx=np.sin(TH)*np.cos(PH); ly=np.sin(TH)*np.sin(PH); lz=np.cos(TH)
    def pot(r,lx,ly,lz):
        x,y,z=r*lx,r*ly,r*lz
        return 1/r+q*(1/np.sqrt((x-1)**2+y**2+z**2)-x)+0.5*(1+q)*(x**2+y**2)
    om=pot(r_side,0.0,1.0,0.0)
    r=np.full(TH.shape,r_side*0.9)
    lo=np.full(TH.shape,1e-3); hi=np.full(TH.shape,min(0.95,2.2*r_side))
    for _ in range(50):
        r=0.5*(lo+hi); v=pot(r,lx,ly,lz); lo=np.where(v>om,r,lo); hi=np.where(v>om,hi,r)
    e=1e-5
    x,y,z=r*lx,r*ly,r*lz
    def P(x,y,z):
        rr=np.sqrt(x*x+y*y+z*z); return 1/rr+q*(1/np.sqrt((x-1)**2+y**2+z**2)-x)+0.5*(1+q)*(x**2+y**2)
    gx=(P(x+e,y,z)-P(x-e,y,z))/(2*e); gy=(P(x,y+e,z)-P(x,y-e,z))/(2*e); gz=(P(x,y,z+e)-P(x,y,z-e))/(2*e)
    g=np.sqrt(gx**2+gy**2+gz**2); nx,ny,nz=-gx/g,-gy/g,-gz/g
    cosb=nx*lx+ny*ly+nz*lz
    dA=r**2*np.sin(TH)*(np.pi/n_th)*(2*np.pi/n_ph)/cosb
    vol=(r**3/3*np.sin(TH)*(np.pi/n_th)*(2*np.pi/n_ph)).sum()
    return dict(x=x,y=y,z=z,nx=nx,ny=ny,nz=nz,g=g,dA=dA,rvol=(3*vol/(4*np.pi))**(1/3))
def lightcurve(phase, incl_deg, q, r1, r2, L2_over_L1=1.0, u=0.35, gexp=0.27, companion_dark=False):
    """phase 0 = star 2 in front of star 1 (inferior conjunction of star 2). Returns normalised flux."""
    i=np.radians(incl_deg); out=[]
    s1=star_surface(q,None,r_side=r1)
    s2=None if companion_dark else star_surface(1/q,None,r_side=r2)
    for p in np.atleast_1d(phase):
        a=2*np.pi*p
        # observer direction in rotating frame of star 1 (x toward companion)
        o=np.array([np.cos(a)*np.sin(i), -np.sin(a)*np.sin(i), np.cos(i)])
        def flux(s,o,other_centre,other_r):
            mu=s['nx']*o[0]+s['ny']*o[1]+s['nz']*o[2]; vis=mu>0
            I=(s['g']/s['g'].mean())**gexp*(1-u*(1-mu))*mu*s['dA']
            if other_r>0:
                dx,dy,dz=s['x']-other_centre[0],s['y']-other_centre[1],s['z']-other_centre[2]
                along=-(dx*o[0]+dy*o[1]+dz*o[2])        # distance toward observer to closest approach
                perp2=dx*dx+dy*dy+dz*dz-along**2
                vis&=~((along>0)&(perp2<other_r**2))
            return (I*vis).sum()
        f1=flux(s1,o,(1,0,0),0 if companion_dark else s2['rvol'])
        if companion_dark: out.append(f1); continue
        o2=np.array([-o[0],-o[1],o[2]])                 # star 2 frame: x axis points to star 1
        f2=flux(s2,o2,(1,0,0),s1['rvol'])
        out.append((f1,f2))
    out=np.array(out)
    if companion_dark: return out/out.mean()
    n1=out[:,0].mean(); n2=out[:,1].mean()
    f=out[:,0]/n1+L2_over_L1*out[:,1]/n2
    return f/f.mean()
