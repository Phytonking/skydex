#!/bin/bash
# Gaia DR4 positions, speeds and single spectra of TIC 259168350 (3) and TIC 199632809 (4, no spectra needed), and template stars
PY=${PY:-python3}; mkdir -p d/3
for s in 3:2254791692203484800 4:1431986081247699200; do n=${s%%:*}; I=${s#*:}
for t in EPOCH_SPECTRUM_RVS EPOCH_PARAMETERS_RVS_SINGLE EPOCH_ASTROMETRY; do curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$t -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/${n}_$t; done; done
$PY -m zipfile -e d/3_EPOCH_SPECTRUM_RVS d/3
$PY tpl.py
