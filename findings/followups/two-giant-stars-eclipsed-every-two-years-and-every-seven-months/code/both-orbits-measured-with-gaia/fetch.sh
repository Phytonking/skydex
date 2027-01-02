#!/bin/bash
# light from ZTF, ASAS-SN and Gaia; Gaia's single speeds and positions, for both stars
mkdir -p d
for v in "aql 4303037990566145664 294.4148 11.1394" "cep 2177140332769310464 319.3604 55.6203";do set -- $v
for t in EPOCH_PHOTOMETRY EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE;do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $2" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$t -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$1.$t;done
for b in g r i;do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$3+$4+0.0006&BANDNAME=$b&FORMAT=csv" -o d/$1.ztf_$b;done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20$2/lc?format=csv" -o d/$1.asas;done
