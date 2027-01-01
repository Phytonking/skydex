import csv;from mast import q
T=open('d/tics.txt').read().split();o=q('Mast.Catalogs.Filtered.Tic',dict(columns='*',filters=[dict(paramName='ID',values=T)]))
K='ID GAIA Tmag Vmag e_Vmag Jmag Hmag Kmag e_Kmag Teff ebv rad mass'.split();w=csv.writer(open('tic.csv','w'));w.writerow(K)
for r in o:w.writerow([r.get(k) for k in K])
