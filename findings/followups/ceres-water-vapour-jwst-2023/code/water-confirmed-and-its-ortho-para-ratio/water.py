"""Cold water vapour in sunlight, from HITRAN lines: which infrared lines shine, and how strongly, for a given spin temperature, rotation temperature and share of ortho water."""
import numpy as np
c2=1.4387769
def load(f):   # main water only, lower level = vibrational ground state
    o=[]
    for l in open(f):
        if l[2]!='1' or len(l)<155:continue
        up,lo=l[67:82].split(),l[82:97].split();a=l[97:112].split();b=l[112:127].split()
        if len(a)<3 or len(b)<3 or lo!=['0','0','0']:continue
        o.append((float(l[3:15]),float(l[25:35]),float(l[45:55]),''.join(up),tuple(map(int,a[:3])),tuple(map(int,b[:3])),float(l[146:153]),float(l[153:160])))
    return o
ortho=lambda q:(q[1]+q[2])%2==1    # ground state levels
def planck(nu,T=5778.):return nu**3/(np.exp(c2*nu/T)-1)
def shine(L,T,band,f_ortho=.75,jmax=6):
    """photons per molecule (relative) in every line of a band"""
    lev={}
    for nu,A,E,up,a,b,gu,gl in L:
        if b[0]<=jmax:lev[b]=(E,gl)
    Z={k:sum(g*np.exp(-c2*(E-(23.7944 if k else 0))/T) for q,(E,g) in lev.items() if ortho(q)==k) for k in(True,False)}
    n={q:(f_ortho if ortho(q) else 1-f_ortho)*g*np.exp(-c2*(E-(23.7944 if ortho(q) else 0))/T)/Z[ortho(q)] for q,(E,g) in lev.items()}
    pump={};tot={}
    for nu,A,E,up,a,b,gu,gl in L:
        if up!=band:continue
        tot[a]=tot.get(a,0)+A
        if b in n:pump[a]=pump.get(a,0)+n[b]*A*gu/gl*planck(nu)/nu**3      # B*J, constants dropped
    return [(1e4/nu,pump.get(a,0)*A/tot[a],a,b,ortho(b)) for nu,A,E,up,a,b,gu,gl in L if up==band and a in pump]
if __name__=='__main__':
    for f,band,nm in(('d/h2o_26.txt','001','2.7 micron'),('d/h2o_63.txt','010','6.3 micron')):
        L=load(f);print(nm,len(L),'lines')
        for T in(8,15,30):
            s=sorted(shine(L,T,band),key=lambda x:-x[1]);m=sum(x[1] for x in s);print(' T',T,'total %.3e'%m,[('%.4f'%w,'%d%d%d-%d%d%d'%(*a,*b),'o' if o else 'p',round(p/m,3)) for w,p,a,b,o in s[:12]])
