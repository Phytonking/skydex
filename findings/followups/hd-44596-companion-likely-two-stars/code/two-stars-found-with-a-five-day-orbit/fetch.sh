#!/bin/bash
# Gaia DR4 single spectra and speeds of HD 44596, template stars, table of normal stars, the entry's pulse delays
I=5499581450730107392; PY=${PY:-python3}; mkdir -p d/sp entry
g(){ curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2; }
g EPOCH_PARAMETERS_RVS_SINGLE rvs1.csv; g EPOCH_SPECTRUM_RVS spec.zip; $PY -m zipfile -e d/spec.zip d/sp
for f in orbit_tools.py pulse_delays.csv; do curl -s -o entry/$f https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/hd-44596-companion-likely-two-stars/$f; done
$PY tpl.py; curl -s -o d/dw.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
