"""How many faint stars stand around here, and the chance that one sits within 0.8 arcsec by luck."""
import csv,math
R=[r for r in csv.DictReader(open('d/near.csv')) if r['phot_g_mean_mag']];n=sum(17.7<float(r['phot_g_mean_mag'])<20 for r in R);print('stars of G 17.7 to 20 within 50 arcsec:',n,'-> chance of one within 0.8 arcsec %.4f'%(n*(0.8/50)**2))
for G in(17.7,19,20):print('a star with M_G 2.5 (radius about 3 Suns) at G %.1f stands %.0f kpc away (0.3 mag dust)'%(G,10**((G-2.5-.3+5)/5)/1000))
