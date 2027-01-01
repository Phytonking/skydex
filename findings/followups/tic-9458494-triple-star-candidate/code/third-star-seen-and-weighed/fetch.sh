#!/bin/bash
# Gaia DR4 spectra, speeds and positions of TIC 9458494 (ESA), template stars, and TESS cutouts (MAST)
PY=${PY:-python3}; mkdir -p d/T d/tc; I=3181375940794005632
for t in EPOCH_SPECTRUM_RVS EPOCH_PARAMETERS_RVS_SINGLE EPOCH_ASTROMETRY; do curl -sL -m 90 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=$t -o d/T_$t; done
$PY -m zipfile -e d/T_EPOCH_SPECTRUM_RVS d/T; $PY tpl.py
for s in 5 32 98 109 110; do curl -sL -m 110 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=73.779993&dec=-11.282444&y=11&x=11&sector=$s" -o d/tc/$s.zip; mkdir -p d/tc/$s; $PY -m zipfile -e d/tc/$s.zip d/tc/$s; done
