"""Do the three masses and sizes give the light we see at Gaia's distance? Dwarf table of Pecaut & Mamajek; coming eclipses"""
import csv,numpy as np,datetime as dt,nb
Q=[l.split() for l in open('d/eem.txt')]; h=next(i for i,l in enumerate(Q) if l and l[0]=='#SpT'); H=Q[h]; T=[]
for l in Q[h+1:]:
    if len(l)<len(H) or l[0][:1] not in 'AFGKM' or not l[0].endswith('V'): continue
    try: T.append([float(l[H.index(k)]) for k in ('Msun','Teff','R_Rsun','M_G','Bp-Rp','M_Ks')])
    except ValueError: pass
T=np.array(sorted(T)); I=lambda m,k:np.interp(m,T[:,0],T[:,k])
b=np.load('d/b1.npy'); DM=5*np.log10(100/1.32458); AG,AK=.16,.02
def tot(s,tab=False):
    M=2*s**3*np.array([1/1.7991424,.7991424/1.7991424,.3881399]); R=s*np.array([1.432759,.8948827,.7681084]); g=[I(m,3)-(0 if tab else 5*np.log10(r/I(m,2))) for m,r in zip(M,R)]; k=[I(m,5)-(0 if tab else 5*np.log10(r/I(m,2))) for m,r in zip(M,R)]; L=10**(-.4*np.array(g)); return -2.5*np.log10(L.sum()),-2.5*np.log10((10**(-.4*np.array(k))).sum()),L/L.sum(),M,R
if __name__=='__main__':
    g,k,f,M,R=tot(1.02); print('masses',np.round(M,2),'sizes',np.round(R,2),'normal sizes',[round(float(I(m,2)),2) for m in M],'light shares in G',np.round(f,3)); print('expected M_G %.2f M_K %.2f; seen M_G %.2f M_K %.2f'%(g,k,12.5108-DM-AG,11.223-DM-AK))
    for s in (.9,.95,1.,1.02,1.05,1.1): g,k,f,M,_=tot(s); print('scale %.2f pair %.2f Suns: distance from G %.0f pc, from K %.0f pc (Gaia %.0f)'%(s,2*s**3,10*10**(.2*(12.5108-AG-g)),10*10**(.2*(11.223-AK-k)),1000/1.32458))
    m,S=nb.run(nb.Q,lo=1600,hi=4700); z=S(np.arange(4300,4700,1.)); print('coming eclipses (sun frame)')
    for t,p,d in nb.eclipses(S,4408,4480,.012)+[e for e in nb.eclipses(S,4590,4660,.012) if 'C' in e[1]]: print(dt.datetime(2014,12,8,12)+dt.timedelta(days=float(t)),p,'distance %.2f Rsun'%(d*215.03))
