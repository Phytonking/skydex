#!/bin/bash
# Gaia DR4 positions, speeds and single spectra of stars A, B and C of TIC 175399745, and template stars
PY=${PY:-python3}; mkdir -p d/A d/B d/C
for s in A:6549311620111081472 B:6549311620110170880 C:6549311624405181824; do n=${s%%:*}; I=${s#*:}
for t in EPOCH_SPECTRUM_RVS EPOCH_PARAMETERS_RVS_SINGLE EPOCH_ASTROMETRY; do curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$t -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/${n}_$t; done
$PY -m zipfile -e d/${n}_EPOCH_SPECTRUM_RVS d/$n; done
$PY tpl.py
