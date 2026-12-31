#!/bin/bash
# TESS cutouts, Gaia DR4 light, speeds table and 43 spectra (ESA), and the ZTF and ASAS-SN tables of the entry
I=4307007639821008384; mkdir -p d/sp_$I entry/222878893; bash get.sh b 285.360948 7.400301 13
g(){ curl -sG -m 110 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PHOTOMETRY d/EPOCH_PHOTOMETRY_$I.csv; g EPOCH_PARAMETERS_RVS_SINGLE d/EPOCH_PARAMETERS_RVS_SINGLE_$I.csv; g EPOCH_SPECTRUM_RVS d/RVS_$I.zip; python3 -m zipfile -e d/RVS_$I.zip d/sp_$I
for f in ztf ground; do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-222878893/$f.csv -o entry/222878893/$f.csv; done
