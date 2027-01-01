"""Table of the LAMOST spectra: position, signal/noise, and the pipeline speed if the header has one."""
import glob,csv
from astropy.io import fits
o=[]
for f in sorted(glob.glob('d/lam/*.fits.gz')):
    try: h=fits.getheader(f)
    except Exception: continue
    o.append([h['OBSID'],h['FIBERID'],h['OBJTYPE'].strip(),h['RA'],h['DEC'],h.get('SNRG'),h.get('SNRR'),h.get('Z'),h.get('CLASS'),h.get('SUBCLASS'),h['DATE-BEG'],h['DATE-END'],h['HELIO_RV'],h['SPID']])
w=csv.writer(open('heads.csv','w')); w.writerow('obsid,fiber,type,ra,dec,snrg,snrr,z,class,sub,beg,end,helio,sp'.split(',')); w.writerows(o); print(len(o)); 
