"""ASAS-SN V3 light curve of the star."""
import requests,os
os.makedirs('d/as',exist_ok=True);s='6543142367741479552';q=requests.get('https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20'+s+'/lc?format=csv',timeout=90);q.raise_for_status();open(f'd/as/{s}.csv','w').write(q.text)
