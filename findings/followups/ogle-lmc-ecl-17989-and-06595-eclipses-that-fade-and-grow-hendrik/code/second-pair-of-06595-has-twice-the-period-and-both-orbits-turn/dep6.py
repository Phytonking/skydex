"""06595: depth of both eclipses by year in the fitted orbit, with the range from redrawn blocks"""
import numpy as np,orb06 as O
q=np.load('d/best06.npy'); B=np.load('d/boot6.npy')
def d(q,Y):
    x=Y-1995.8-9000/365.25+np.arange(2650)/2650*O.P0/365.25; m=O.model(q,x); p=((9000+x*365.25-6000)/O.P0)%1; o=[]
    for a,b in ((.2,.65),(.7,1.15)): k=((p-a)%1)<(b-a); j=m[k].argmin(); o+=[-m[k][j],p[k][j]]
    return o
if __name__=='__main__':
    L=[]
    for Y in (1993,1996,1999,2002,2005,2008,2010,2012,2014,2016,2018,2020,2022,2024,2026,2028,2030,2035,2040):
        b=np.array([d(z,Y) for z in B]); c=d(q,Y); lo,hi=np.percentile(b[:,[0,2]].mean(1),[2.5,97.5]); print(Y,'eclipse 1 %.1f%% at %.3f, eclipse 2 %.1f%% at %.3f; mean depth 95%% %.1f to %.1f'%(*c,lo,hi)); L.append((Y,(c[0]+c[2])/2))
    open('p_model.csv','w').write('x,y\n'+''.join('%d,%.1f\n'%v for v in L))
