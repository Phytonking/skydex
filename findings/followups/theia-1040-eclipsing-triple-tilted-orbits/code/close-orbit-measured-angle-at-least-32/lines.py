"""Chart data (misfit against the distance of each orbit from edge-on) and masses."""
import joint,astro,rob,close
from joint import *
joint.FL=.3
def root(fm,M):m=np.linspace(.05,3,60000);return m[np.argmin(abs(m**3/(M+m)**2-fm))]
if __name__=='__main__':
    T_=times();g=np.r_[np.arange(126,180,3.),179];a=np.array([astro.best(np.radians(i))[0] for i in g])
    with Pool(8) as p:b=np.array([r[3]+r[4] for r in p.map(both,[(i,1.,T_,1.) for i in g],1)])
    for n,c in(('pos',a),('time',b)):c=c-c.min();open(f'c_{n}.csv','w').write('y,d\n'+''.join('%.0f,%.2f\n'%(i-90,v) for i,v in zip(g,c) if v<45)[:-1]+'\n');print(n,[(int(i-90),round(float(v),1)) for i,v in zip(g,c)])
    rows=[l for l in open('big.txt') if l[:4] in('0.30','0.35','0.40','0.45','0.50','0.55','0.60','0.70','0.80','0.90','1.00','1.10','1.25','1.40','1.70','2.00')]
    M=[];
    for l in open('big.txt').read().split('best over')[0].replace('\n ',' ').split('\n'):
        q=l.replace('[',' ').replace(']',' ').split()
        if len(q)==17 and q[0][0] in '012':M.append([float(x) for x in q[1:]])
    M=np.array(M);I=np.array((90,88,86,85,84,83,82,81,80,79,78,76,74,72,70,67));m=M.min(0);print('close',dict(zip(I.tolist(),m)),M.shape);k=I<=86;open('c_close.csv','w').write('y,d\n'+''.join('%d,%.1f\n'%(90-i,v) for i,v in zip(I[k],m[k]) if v<65))
    P1=1.6677;x=astro.best(np.radians(155))[1]
    for m1 in(1.0,1.1,1.25):
        for K in(70,74,79):
            m2=root(1.03615e-7*P1*K**3/np.sin(np.radians(82))**3,m1);m3=root((x[3]/1.55)**3/(x[0]/365.25)**2,m1+m2);ab=((m1+m2)*(P1/365.25)**2)**(1/3)*215.03;print('bright star %.2f, K %d: close companion %.2f, third star (dark) %.2f, separation %.1f Rsun'%(m1,K,m2,m3,ab))
    print('locked star of 1.15 Rsun turns with %.0f km/s'%(2*np.pi*1.15*695700/P1/86400))
