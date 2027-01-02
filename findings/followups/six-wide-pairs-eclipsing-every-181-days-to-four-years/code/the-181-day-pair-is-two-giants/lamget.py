"""LAMOST medium-resolution data: the pair on two nights, ten single cool giants of the same field as templates, and stars of the same two plates within 0.6 degrees for the speed scale."""
import os,re,sys,csv,subprocess,pandas as pd
from concurrent.futures import ThreadPoolExecutor
U='https://www.lamost.org/dr12/v1.1/'
T=[609309018,1044009209,785004038,624716115,1044015134,684805107,702704100,685005020,684307119,788009160]  # chosen by temperature 4300 to 4950 K, log g below 2.9 and signal from a list that had been cut short by a time limit
get=lambda u,o:subprocess.run(['curl','-sL','-m','600',U+u,'-o',o])
def table(o,f0):
    x=open(o).read();f=re.findall(r'<FIELD[^>]*name="([^"]*)"',x);assert '</VOTABLE>' in x[-300:],o+' was cut short, fetch again'
    return [dict(zip(f,re.findall(r'<TD>(.*?)</TD>',r.replace('<TD/>','<TD></TD>'),re.S))) for r in re.findall(r'<TR>(.*?)</TR>',x,re.S)]
if __name__=='__main__':
    if not os.path.exists('d/near.xml'):get('medvoservice/conesearch?ra=38.394534&dec=58.257899&sr=0.6','d/near.xml')
    d=pd.DataFrame(table('d/near.xml',0));d=d[(d.coadd=='1')&(d.band=='R')];d['obsid']=d.obsid.astype(int)
    for c in('rv_br0','snr'):d[c]=pd.to_numeric(d[c],errors='coerce')
    n=d.obsid//1000;a=d[(n.between(702701,702716)|n.between(715101,715116))&(d.rv_br0>-900)&(d.snr>20)];a[['obsid','gaia_source_id','snr','rv_br0','obsdate']].to_csv('d/plate702.csv',index=False);print(len(a),'stars with spectra on the two nights')
    with ThreadPoolExecutor(4) as p:list(p.map(lambda o:os.path.exists(f'd/lam/{o}.gz') or get(f'medspectrum/fits/{o}',f'd/lam/{o}.gz'),[702713072,715113072,*T]))
    i=','.join(sorted({v for v in a.gaia_source_id if v and v.isdigit()}))
    subprocess.run([sys.executable,'tap.py','d/platerv.csv',f'SELECT source_id, radial_velocity, radial_velocity_error, rv_nb_transits FROM gaiadr4.gaia_source WHERE source_id IN ({i})'])
