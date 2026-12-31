import numpy as np,data
P=143.3; D=data.load()
for n,(t,y,e) in D.items():
    k=(y>4.5*e)&(y>.05); print(n,len(t),'noise %.3f'%np.median(e)); seen=[]
    for i in np.flatnonzero(k):
        nt=np.floor(t[i]+.2)
        if seen and seen[-1]==nt: continue
        seen.append(nt); q=np.floor(t+.2)==nt; j=np.flatnonzero(q)[y[q].argmax()]; print('  %.1f %.2f mag, day %.1f, inner dist %.3f %s'%(t[j],y[j],(t[j]-9924.2)%P,data.inner(t[j]),'(inner)' if data.inner(t[j])<.045 and n!='MACHO' else '***'))
