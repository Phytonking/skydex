"""The one clear star below 4 errors: entry's own recipe and mine on the same spectrum."""
import csv,numpy as np
from lines import ew,C
P={r['gaia']:r for r in csv.DictReader(open('pick.csv')) if r['gaia']==r['li_star']};r=P['3804700459949585408'];w,f,v=np.load(f"d/sp/{r['targetid']}.npy").astype(float);x=w/(1+float(r['vrad'])/C);k=abs(x-6709.7)<11
q=(abs(x-6709.7)<1.5)&(v>0);s=(abs(x-6709.7)>3)&(abs(x-6709.7)<11)&(v>0)
for _ in range(2):p=np.polyfit(x[s]-6709.7,f[s],1,w=np.sqrt(v[s]));z=(f-np.polyval(p,x-6709.7))*np.sqrt(v);s&=abs(z)<3.5
c=np.polyval(p,x-6709.7);print('entry recipe %.0f mA'%(((1-f[q]/c[q])*.8/(1+float(r['vrad'])/C)).sum()*1000),'mine %.0f +- %.0f'%ew(x,f,v,6709.7),'noise only %.0f'%(1000*.8*np.sqrt((1/v[q]).sum())/c[q].mean()))
print(np.round(x[k]-6709.7,1).tolist());print(np.round(f[k]/np.median(f[k]),2).tolist());print(np.round(1/np.sqrt(np.maximum(v[k],1e-9))/np.median(f[k]),2).tolist())
