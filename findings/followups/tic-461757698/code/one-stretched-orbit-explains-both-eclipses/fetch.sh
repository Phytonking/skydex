#!/bin/bash
# TESS cutouts, Gaia DR4 light, speeds table and 17 spectra (ESA), the ASAS-SN table of the entry, and the dwarf table of Pecaut & Mamajek
I=5998833190887565952; mkdir -p d/sp_$I entry/461757698; bash get.sh a 231.794880 -47.588349 13
g(){ curl -sG -m 110 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PHOTOMETRY d/EPOCH_PHOTOMETRY_$I.csv; g EPOCH_PARAMETERS_RVS_SINGLE d/EPOCH_PARAMETERS_RVS_SINGLE_$I.csv; g EPOCH_SPECTRUM_RVS d/RVS_$I.zip; python3 -m zipfile -e d/RVS_$I.zip d/sp_$I
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-461757698/ground.csv -o entry/461757698/ground.csv
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o d/eem.txt
