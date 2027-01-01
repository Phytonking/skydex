"""Star A: orbit from positions alone, speeds alone, and both; companion mass; halves; redrawn visits; flux share of the companion from the two sizes."""
import starA
from starA import *
NN=len(d['y'])
def st(rng,n):return [[np.log(.76*rng.uniform(.97,1.03)),rng.uniform(.05,.6),rng.uniform(0,.76),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.9,.9),.9,10.5] for _ in range(n)]
XS=[.01,.05,.05,.3,.3,.1,.1,1.]
def run(a):
    q,sel,ja,jv,loss=a;starA.JA,starA.JV=ja,jv
    r=least_squares(lambda z:joint(z,sel=sel),q,x_scale=XS,bounds=([-5,0,-9,-20,-20,-.9999,0,0],[3,.93,9,20,20,.9999,9,60]),max_nfev=200,loss=loss,f_scale=3.);return 2*r.cost,r.x
def m2(f,M1):
    m=.5
    for _ in range(80):m=(f*(M1+m)**2)**(1/3)
    return m
def derived(q,p):
    P=np.exp(q[0]);px=p[4]+.053;si=np.sqrt(1-q[5]**2);aK=q[7]/KM*P*np.sqrt(1-q[1]**2)/(2*np.pi)/si;ap=q[6]/px;return P*365.25,px,np.degrees(np.arccos(q[5])),ap,aK,[(M,m2(aK**3/P**2,M),m2(ap**3/P**2,M)) for M in(.9,1.,1.1)]
if __name__=='__main__':
    rng=np.random.default_rng(1);al=(slice(None),slice(None));S=st(rng,54)
    with Pool(9) as p:
        ja,jv=.0,1.
        for it in range(3):
            R=p.map(run,[(q,al,ja,jv,'linear') for q in S],chunksize=2);c,q=min(R,key=lambda r:r[0]);starA.JA,starA.JV=ja,jv
            for j in np.geomspace(.001,2,150):
                starA.JA=j
                if (joint(q,True)[0]**2).sum()<NN-10:break
            ja=starA.JA
            for j in np.linspace(0,8,161):
                starA.JV=j
                if (joint(q,True)[1]**2).sum()<30-5:break
            jv=starA.JV;S=[q]+st(rng,8);print('it',it,'chi2 %.1f extra noise %.3f mas %.2f km/s'%(c,ja,jv))
        c,q=min(p.map(run,[(x,al,ja,jv,'linear') for x in S]),key=lambda r:r[0]);starA.JA,starA.JV=ja,jv;r1,r2,pp,g=joint(q,True);np.save('A_q.npy',np.r_[q,ja,jv])
        print('joint chi2 %.1f'%c,'P e T w O cosi a K',np.round(np.r_[np.exp(q[0])*365.25,q[1:]],4),'parallax %.3f mean speed %.2f'%(pp[4],g));print(derived(q,pp))
        n=np.arange(NN);m=np.arange(30);J=[(n[n%2==0],slice(None)),(n[n%2==1],slice(None)),(n[:NN//2],slice(None)),(n[NN//2:],slice(None)),(slice(None),m[:0]+0),(slice(None),m[m%2==0]),(slice(None),m[m%2==1])]
        for l,s,r in zip(['positions odd','positions even','positions first half','positions second half','positions only','speeds odd','speeds even'],J,p.map(run,[(q,s,ja,jv,'linear') for s in J])):
            print(l,'P %.1f e %.2f tilt %.1f a %.3f K %.1f'%(np.exp(r[1][0])*365.25,r[1][1],np.degrees(np.arccos(r[1][5])),r[1][6],r[1][7]))
        B=p.map(run,[(q,(np.sort(rng.integers(0,NN,NN)),np.sort(rng.integers(0,30,30))),ja,jv,'linear') for _ in range(180)],chunksize=4);O=[]
        for _,x in B:
            x=x.copy();D=derived(x,joint(x,True)[2]);O.append([D[0],x[1],D[2],x[6],x[7],D[3],D[4],D[5][1][1],D[5][1][2],D[1]])
        for l,z in zip('P e tilt a_light_mas K a_light_au a_speed_au M2_speed M2_light plx'.split(),np.array(O).T):print(l,np.round(np.percentile(z,[2.5,16,50,84,97.5]),3))

        # one size for both: companion gives no light, a_light = a_speed
        def tied(z):
            P=np.exp(z[0]);px=3.15-.053;return np.r_[z[:6],z[6]/KM*P*np.sqrt(1-z[1]**2)/(2*np.pi)/np.sqrt(1-z[5]**2)*3.15,z[6]]
        def rt(x0,sel=al):return least_squares(lambda z:joint(tied(z),sel=sel),x0,x_scale=XS[:6]+[1.],bounds=([-5,0,-9,-20,-20,-.9999,0],[3,.93,9,20,20,.9999,60]))
        f=min((rt(np.r_[np.array(s_)[:6],10.5]) for s_ in [q]+st(rng,30)),key=lambda r:r.cost);x=tied(f.x);print('dark companion: chi2 %.1f'%(2*f.cost),np.round(np.r_[np.exp(x[0])*365.25,x[1:]],3),derived(x,[0,0,0,0,3.097])[5])
        bb=[]
        for _ in range(150):
            r=rt(f.x,(np.sort(rng.integers(0,NN,NN)),np.sort(rng.integers(0,30,30))));x=tied(r.x);bb.append([np.exp(x[0])*365.25,x[1],np.degrees(np.arccos(x[5])),x[7],derived(x,[0,0,0,0,3.097])[5][1][1]])
        for l,z in zip('P e tilt K M2'.split(),np.array(bb).T):print('dark, redrawn',l,np.round(np.percentile(z,[2.5,16,50,84,97.5]),3))
