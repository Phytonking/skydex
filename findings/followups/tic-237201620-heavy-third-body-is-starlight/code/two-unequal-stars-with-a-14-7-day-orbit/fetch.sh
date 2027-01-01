#!/bin/bash
# Gaia DR4 single spectra and speeds of TIC 237201620, template stars, eclipse times of the entry, TESS light curves (QLP)
I=2264792849966737152; PY=${PY:-python3}; mkdir -p d/sp d/lc entry
g(){ curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2; }
g EPOCH_PARAMETERS_RVS_SINGLE rvs1.csv; g EPOCH_SPECTRUM_RVS spec.zip; $PY -m zipfile -e d/spec.zip d/sp
curl -s -o entry/eclipse_times.csv https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-237201620-heavy-third-body-is-starlight/eclipse_times.csv
$PY tpl.py; $PY qlp.py 237201620
