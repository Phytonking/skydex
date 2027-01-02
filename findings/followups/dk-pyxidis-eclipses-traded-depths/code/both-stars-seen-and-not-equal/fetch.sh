#!/bin/bash
# Gaia DR4 single spectra of DK Pyxidis (ESA); tables of the entry
PY=${PY:-python3};mkdir -p d/dk/rvs entry;ID=5542734460327485184
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/dk/$2; }
gd EPOCH_PARAMETERS_RVS_SINGLE single.csv & (gd EPOCH_SPECTRUM_RVS rvs.zip;$PY -m zipfile -e d/dk/rvs.zip d/dk/rvs) &
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/dk-pyxidis-eclipses-traded-depths/tess.csv -o entry/tess.csv
wait
