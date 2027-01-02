#!/bin/bash
# TESS cutouts of eight sectors (MAST); Gaia DR4 brightness readings (ESA)
PY=${PY:-python3};mkdir -p d/tc;i=2059027048526862208
curl -sL -m 90 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $i" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY -o d/ph_$i
for s in 14 15 41 54 55 75 81 82;do curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=302.09613&dec=35.4593&x=11&y=11&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s;done
