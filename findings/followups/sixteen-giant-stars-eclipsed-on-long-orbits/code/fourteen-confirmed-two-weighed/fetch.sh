#!/bin/bash
# the finding's tables; Gaia orbits, light, speeds, spectra and positions; ASAS-SN, ASAS-3 and ZTF light
mkdir -p d entry;PY=${PY:-python3};K=sixteen-giant-stars-eclipsed-on-long-orbits
for f in giants-catalog.csv giants-dips.csv;do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/$K/$f -o entry/$f;done
$PY -c "
import csv
for i,r in enumerate(csv.DictReader(open('entry/giants-catalog.csv'))):print('s%02d'%(i+1),r['gaia_dr4'],r['ra'],r['dec'])" > d/list
I=$(cut -d' ' -f2 d/list | paste -sd,);$PY tap.py d/nss.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($I)"
g(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $2" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$3 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$1.$4;}
while read k i ra de;do g $k $i EPOCH_PHOTOMETRY EPOCH_PHOTOMETRY;curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20$i/lc?format=csv" -o d/$k.asas
case $k in s01|s02|s03)for t in SINGLE DOUBLE;do g $k $i EPOCH_PARAMETERS_RVS_$t EPOCH_PARAMETERS_RVS_$t;done;g $k $i EPOCH_ASTROMETRY EPOCH_ASTROMETRY;g $k $i EPOCH_SPECTRUM_RVS sp.zip;;esac
case $k in s06|s09|s10|s14|s15)for b in g r i;do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$ra+$de+0.0006&BANDNAME=$b&FORMAT=csv" -o d/$k.ztf_$b;done;;esac;done < d/list
while read k p;do curl -sL "http://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?$p,asas3" -o d/$k.a3;done <<X
s01 073107-3835.8
s02 120136-6443.4
s04 172822-4600.8
s05 094630-6222.4
s07 082153-3330.8
s08 070928-2031.9
X
