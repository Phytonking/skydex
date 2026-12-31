#!/bin/bash
# OGLE light of both stars, Gaia DR4 visits of 28161, MACHO light (NCI Australia, field 55 tile 3008), TESS cutouts (9x9 pixels, all sectors)
mkdir -p d; O=https://www.astrouw.edu.pl/ogle; S=4662281355975897344
for n in 28161 03906; do for b in I V; do curl -s $O/ogle3/OIII-CVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-$n.dat -o d/ogle3_${b}_$n.dat; curl -s $O/ogle4/OCVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-$n.dat -o d/ogle4_${b}_$n.dat; done; done
for f in d/ogle*.dat; do grep -q "<" $f && rm -f "$f"; done   # OGLE answers with a web page when a star has no file
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $S" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/EP_28161.csv
curl -sL https://macho.nci.org.au/macho_photometry/F_55/F_55.3008.gz -o d/F.gz
for i in 33 176 29 $(cat ids.txt); do zcat d/F.gz | awk -F';' -v n=$i '$4==n' > d/macho_$i.txt; done
bash get.sh 28161 74.73517 -66.02153
