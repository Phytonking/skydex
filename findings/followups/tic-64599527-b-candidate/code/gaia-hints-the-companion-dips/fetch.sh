#!/bin/bash
# Gaia DR4 brightness and scan angles of both stars (ESA); TESS cutouts of eight sectors (MAST)
PY=${PY:-python3};mkdir -p d/tc
for i in 5611405700286465024 5611405700298272512;do for p in ph:EPOCH_PHOTOMETRY as:EPOCH_ASTROMETRY cc:EPOCH_PHOTOMETRY_CCD;do
curl -sL -m 90 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $i" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=${p#*:} -o d/${p%%:*}_$i;done;done
# a cutout that arrives as a web page instead of a zip file has to be asked for again
for s in 7 33 34 87 88 109 110 111;do curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=107.039185&dec=-25.169002&x=13&y=13&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s;done
