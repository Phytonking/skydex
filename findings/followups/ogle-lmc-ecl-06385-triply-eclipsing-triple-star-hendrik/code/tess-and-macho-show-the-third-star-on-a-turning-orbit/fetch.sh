#!/bin/bash
# OGLE-III/IV light, MACHO light (NCI Australia, star 1.3812.186), Gaia DR4 visits, TESS cutouts (15x15 pixels)
mkdir -p d; cd d; O=https://www.astrouw.edu.pl/ogle; S=4661257710687207296
for b in I V; do curl -s $O/ogle3/OIII-CVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-06385.dat -o ogle3_${b}_06385.dat; curl -s $O/ogle4/OCVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-06385.dat -o ogle4_${b}_06385.dat; done
curl -sL https://macho.nci.org.au/macho_photometry/F_1/F_1.3812.gz -o F_1.3812.gz; zcat F_1.3812.gz | awk -F';' '$4==186' > macho_06385.txt
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $S" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o EPOCH_PHOTOMETRY_$S
for s in {1..13} {27..39} {61..69} 87 88 89 90 93 94 95 96 97 98; do echo $s; done | xargs -P 6 -L 1 bash -c 'curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=76.02325&dec=-68.85547&y=15&x=15&sector=$0" -o tc_$0.zip; mkdir -p tc_$0; python3 -m zipfile -e tc_$0.zip tc_$0'
