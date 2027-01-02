#!/bin/bash
# light from ZTF, ASAS-SN and Gaia; Gaia's single speeds and spectra; LAMOST list and spectra
mkdir -p d/lam;I=458187596477220608
g(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/a.$2;}
for t in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE;do g $t $t;done;g EPOCH_SPECTRUM_RVS sp.zip
for b in g r i;do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+38.3945+58.2579+0.0006&BANDNAME=$b&FORMAT=csv" -o d/a.ztf_$b;done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20$I/lc?format=csv" -o d/a.asas
cp tpl.csv d/;${PY:-python3} lamget.py
