#!/bin/bash
# TESS cutouts (MAST), Gaia DR4 speeds, 25 FEROS spectra (ESO); stars.csv (Gaia DR4) and eso.csv (list of spectra) are attached
mkdir -p d/f; bash get.sh w 78.719797 -29.729624 15
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 2954369296952014976" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE -o d/EPOCH_PARAMETERS_RVS_SINGLE.out
tail -n +2 eso.csv | cut -d, -f1 | grep -v ADP.2026-04-16 | xargs -P 4 -I{} curl -sL -m 200 https://dataportal.eso.org/dataPortal/file/{} -o d/f/{}.fits
