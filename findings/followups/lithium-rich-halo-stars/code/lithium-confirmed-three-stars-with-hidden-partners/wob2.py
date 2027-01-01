"""Close look at one star: best orbit, period landscape, null simulations, halves of the data."""
import sys,csv,numpy as np
import wob;from wob import *
T=sys.argv[1];wob.T=T
if __name__=='__main__':
    d=reduce_epochs(list(csv.DictReader(open(f'd/ea/{T}.csv'))));w=1/d['s'];i,o=one(T);print(T,'passes %d P %.1f d e %.2f size %.3f mas tilt %.0f parallax %.3f | gain over straight %.1f, bent %.1f | scatter %.2f -> %.2f'%o,'median error %.3f mas'%np.median(d['s']))
    c=[lsq(base(d,k),d['y'],w)[1] for k in(1,2,3)];print('straight, bent, twice bent chi2:',np.round(c,1))
    P,ch=period_scan(d,w);j=np.argsort(ch);u=[]
    for a in j:
        if all(abs(1/P[a]-1/x)>.15 for x,_ in u):u.append((P[a],ch[a]))
        if len(u)==8:break
    print('round orbits, best periods (d) and chi2:',[(round(p*365.25,1),round(x,1)) for p,x in u])
    with Pool(9) as p:x=np.array(p.map(null,range(120)))
    print('invented single stars: median gain %.1f largest %.1f'%(np.median(x),x.max()))
    r=d['y']-base(d)@lsq(base(d),d['y'],w)[0];z=r*w;q=np.argsort(-abs(z))[:6];print('worst passes (time, errors):',[(round(d['t'][a],2),round(z[a],1)) for a in q])
    for cut in(3,5):
        m=np.ones(len(z),bool);m[q[:cut]]=False;e={k:v[m] for k,v in d.items()};b=fit(e,npeak=4);k=max(1,b['chi2']/(m.sum()-12));print('without the worst',cut,': gain %.1f P %.1f'%((lsq(base(e),e['y'],1/e['s'])[1]-b['chi2'])/k,b['P']*365.25))
