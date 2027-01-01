#!/bin/bash
# Gaia DR4 single spectra and both speed tables of TYC 5927-537-1, template stars, table of normal stars
I=2968089724602883968; PY=${PY:-python3}; mkdir -p d/sp
g(){ curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2; }
g EPOCH_PARAMETERS_RVS_SINGLE rvs1.csv; g EPOCH_PARAMETERS_RVS_DOUBLE rvs2.csv; g EPOCH_SPECTRUM_RVS spec.zip; $PY -m zipfile -e d/spec.zip d/sp
$PY tpl.py; $PY tpl2.py; curl -s -o d/dw.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
