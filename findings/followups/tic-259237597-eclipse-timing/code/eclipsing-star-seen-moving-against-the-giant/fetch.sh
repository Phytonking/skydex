#!/bin/bash
# Gaia DR4 single spectra and speeds of the giant (ESA), and quiet template stars
PY=${PY:-python3};mkdir -p d/G;I=2261505172761087872
for t in EPOCH_SPECTRUM_RVS EPOCH_PARAMETERS_RVS_SINGLE;do curl -sL -m 90 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=$t -o d/G_$t;done
$PY -m zipfile -e d/G_EPOCH_SPECTRUM_RVS d/G;$PY tpl.py
