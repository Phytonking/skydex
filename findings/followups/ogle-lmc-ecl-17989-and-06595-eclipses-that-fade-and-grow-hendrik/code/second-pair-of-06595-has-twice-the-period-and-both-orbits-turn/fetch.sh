#!/bin/bash
# OGLE light and Gaia DR4 visits of both stars, MACHO light of 06595 (NCI Australia, star 10.3922.41), TESS cutouts of 06595 (9x9 pixels, all sectors)
mkdir -p d; O=https://www.astrouw.edu.pl/ogle
for n in 17989 06595; do for b in I V; do curl -s $O/ogle3/OIII-CVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-$n.dat -o d/ogle3_${b}_$n.dat; curl -s $O/ogle4/OCVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-$n.dat -o d/ogle4_${b}_$n.dat; done; done
for S in 4655203284251235584 4658473644116390144; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $S" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/EP_$S.csv; done
curl -sL https://macho.nci.org.au/macho_photometry/F_10/F_10.3922.gz -o d/F10.gz; zcat d/F10.gz | awk -F';' '$4==41' > d/macho_41.txt
bash get.sh 06595 76.14942 -69.59206
