#!/bin/bash
# Gaia DR4 single spectra and speeds of V542 Lyrae (ESA); tables and model of the entry
PY=${PY:-python3};mkdir -p d/rvs entry;ID=2100107208087937152
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2; }
gd EPOCH_PARAMETERS_RVS_SINGLE single.csv & (gd EPOCH_SPECTRUM_RVS rvs.zip;$PY -m zipfile -e d/rvs.zip d/rvs) &
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/v542-lyrae-eclipses-changing/eclipse_model.py -o entry/eclipse_model.py
wait
