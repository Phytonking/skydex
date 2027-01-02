#!/bin/bash
# the finding's tables and ASAS-SN light of the nine stars it lists, plus seven neighbours of similar brightness for six of them
mkdir -p d entry;PY=${PY:-python3};B=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/fourteen-stars-with-deep-or-repeated-fadings
for f in catalog.csv nights_1.csv nights_2.csv nights_3.csv;do curl -s $B/$f -o entry/$f;done
# list of stars: short name, Gaia DR4 number, RA, Dec
$PY -c "
import csv
for i,r in enumerate(csv.DictReader(open('entry/catalog.csv'))):print('f%02d'%(i+1),r['gaia_dr4'],r['ra_deg'],r['dec_deg'])" > d/list
A="https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20"
while read k i ra de;do curl -s "$A$i/lc?format=csv" -o d/$k.asas;done < d/list
# neighbours: the seven nearest stars within 0.3 degrees in a small range of G
while read k lo hi;do set -- $k $lo $hi $(grep $k d/list);$PY tap.py d/nb_$1.csv "SELECT source_id, ra, dec, phot_g_mean_mag, DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',$6,$7)) AS dist FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$6,$7,0.3)) AND phot_g_mean_mag BETWEEN $2 AND $3"
$PY -c "
import pandas as pd
d=pd.read_csv('d/nb_$1.csv').sort_values('dist');d=d[d.dist>.01]
for i,s in enumerate(d.source_id.head(7)):print('$1n%d'%i,s)" | while read n s;do curl -s "$A$s/lc?format=csv" -o d/$n.asas;done;done <<X
f01 14.7 15.4
f03 16.4 17.1
f04 14.3 15.2
f05 15.1 15.8
f12 15.6 16.3
f14 16.0 16.7
X
