"""Changes of the star image from one Makemake visit to the next (focus): first two patterns per filter"""
from psf import *
from moon import deriv
def jobv(k):
    fl,v,C=k; fr=[f for f in m if f['filt']==fl and f['visit']==v]
    for f in fr: f['good']=np.ones_like(f['ok']);f['m']=f['F']*star(C,f)
    for it in range(3):
        for f in fr: centre(C,f,clip=5,tol=.05)
    # star image of this visit as a change on top of the mean one
    return fl,v,build(fr,sub=[f['m'] for f in fr],reg=.3)
if __name__=='__main__':
    P=pickle.load(open('d/psfM.pkl','rb')); J=[(fl,v,P[fl]) for fl in P for v in sorted({f['visit'] for f in m if f['filt']==fl})]
    with Pool(8) as p: r=p.map(jobv,J)
    out={}
    for fl in P:
        A=np.array([x[2].ravel() for x in r if x[0]==fl]); A=A-A.mean(0); U,S,V=np.linalg.svd(A,full_matrices=False); print(fl,'share of change',np.round(S**2/np.sum(S**2),2)); out[fl]=deriv(P[fl])+[V[i].reshape(N,N)*.02/abs(V[i]).max() for i in (0,1)]
    pickle.dump(out,open('d/basis.pkl','wb'))
