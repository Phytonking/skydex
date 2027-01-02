"""Does each set of data predict the others? Round orbit."""
from three import *
import gaia
def gf(P2,**k):
    o=ofit((P2,1e-4,0.),full=True,**k);return o
def table(name,**k):
    """best period on a fine grid, then what it says about the two TESS sectors"""
    G=np.arange(170,192,.25);Z=[ofit((g,1e-4,0.),**k) for g in G];g=G[int(np.argmin(Z))];o=gf(g,**k);p=o[1];X=lambda q:np.array(kep(q,g,1e-4,o[5]));A=np.hypot(*p[2:]);ph=(o[5]+g*np.arctan2(p[3],p[2])/2/np.pi)%g
    print('%s: P %.2f (+-%.2f), size %.2f min, farthest at day %.1f'%(name,g,np.ptp(G[np.array(Z)<min(Z)+1])/2,A,1500+(ph-1500)%g));return g,o
s58=TB<3000
if __name__=='__main__':
    gg,o=table('Gaia brightness alone',useT=False)
    for n,k in(('sector 58',s58),('sector 85',~s58)):
        x=TB[k];y=YB[k]
        for P2 in(gg,):
            m=o[1][1]*(x-1500)/1000+o[1][0]+np.array(kep(x,P2,1e-4,o[5])).T@o[1][2:];a=np.polyfit(x,y,1)[0]*25;b=np.polyfit(x,m,1)[0]*25;print('   %s: drift seen %+.2f min in 25 days, foretold by Gaia alone %+.2f'%(n,a,b))
    table('TESS and Gaia brightness')
    # bands
    for band in('bp','rp'):
        T_,F_,E_=gaia.gaia(band);sv=(globals()['t'],f,e_)
        import joint as J;J.t,J.f,J.e_=T_,F_,E_;gaia.t=T_;r=ofit((181.,1e-4,0.),ok=np.ones(len(T_),bool),useT=False,full=True,jit=.006);b=np.clip(abs(r[2])/(1.48*np.median(abs(r[2]))),0,99)<4.5
        c1=ofit((181.,1e-4,0.),ok=b,useT=False,full=True,jit=.006);J.kepo=None
        def steady():
            k=J.kep;J.kep=lambda x,*a:(np.zeros(len(x)),np.zeros(len(x)))
            try:return ofit((181.,1e-4,0.),ok=b,useT=False,jit=.006)
            finally:J.kep=k
        c0=steady();print('Gaia %s alone: %d visits, steady %.1f, with 181 days %.1f, size %.2f min, farthest at day %.1f'%(band,b.sum(),c0,c1[0],np.hypot(*c1[1][2:]),1500+(c1[5]+181*np.arctan2(c1[1][3],c1[1][2])/2/np.pi-1500)%181))
        J.t,J.f,J.e_=sv;gaia.t=sv[0]
    # positions alone: where is the pair on its widest swing? the eclipses should then be neither early nor late
    for P2 in(180.,181.,182.):
        c,z=pos(P2,1e-6,1500.,True);M=np.array([[z[7],z[8]],[z[5],z[6]]])   # north, east against cos, sin
        U,S,V=np.linalg.svd(M);ph=np.degrees(np.arctan2(V[0,1],V[0,0]))%180;inc=np.degrees(np.arccos(S[1]/S[0]));o=gf(P2);d=o[1][2:];q=np.degrees(np.arctan2(d[1],d[0]));Tx=1500.
        zero=(q+90+360*(o[5]-1500)/P2)%180;print('P %.0f: positions: gain %.1f, half axis %.3f x %.3f mas, tilt %.0f; widest at phase %.0f deg, eclipses on time at phase %.0f deg (mod 180), difference %.0f'%(P2,AC0-c,*S,inc,ph,zero,(ph-zero+90)%180-90),'line of nodes %.0f deg'%(np.degrees(np.arctan2(U[1,0],U[0,0]))%180))
