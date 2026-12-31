"""One line per crossing: centre of the lost light (time), its length on data, survey"""
import numpy as np,data,cand
D=data.load(); P=143.3; out=[]
def add(sv,t,y,e,lo,hi):
    k=(t>lo)&(t<hi); a=y[k]>np.maximum(4*e[k],.05); T,Y=t[k][a],y[k][a]
    if a.any(): out.append((np.average(T,weights=Y),T.max()-T.min(),Y.max(),a.sum(),sv))
t,y,e=D['MACHO']
for d0,d1 in ((96,104),(139,146)):
    for k in range(-79,-55): add('MACHO',t,y,e,9924.2+P*k+d0,9924.2+P*k+d1)
t,y,e=D['OGLE-IV']; m=(t>7400); t,y,e=t[m],y[m],e[m]
for d0,d1 in ((-2.5,2.5),(71,78)):
    for k in range(-18,5): add('OGLE',t,y,e,9924.2+P*k+d0,9924.2+P*k+d1)
for s,E,w in ((1,8347.5,1.2),(4,8427.3,1.),(7,8492.1,1),(10,8573.3,1),(12,8635.3,.8),(28,9064.2,.8),(33,9207.35,1),(36,9287.9,1),(38,9352.05,1),(67,10141.57,.6),(88,10715.2,2.7),(96,10927.8,.8)):
    T,z,k=cand.prof(s,E,w); q=(~k)&(z[0]<-7); out.append((np.average(T[q],weights=-z[0][q]),T[q].max()-T[q].min()+.125,-2.5*np.log10(1+z[0][q].min()/100),q.sum(),'TESS'))
out.sort(); np.savetxt('events.csv',[(o[0],o[1],o[2],o[3],{'MACHO':0,'OGLE':1,'TESS':2}[o[4]]) for o in out],fmt='%.3f',delimiter=',',header='time,length,depth,points,survey(0 MACHO 1 OGLE 2 TESS)',comments='')
if __name__=='__main__':
    for o in out: print('%-5s %.2f %.1f day %.2f length %.2f depth %.2f n %d'%(o[4],o[0],1995.8+o[0]/365.25,(o[0]-9924.2+3)%P-3,o[1],o[2],o[3]))
