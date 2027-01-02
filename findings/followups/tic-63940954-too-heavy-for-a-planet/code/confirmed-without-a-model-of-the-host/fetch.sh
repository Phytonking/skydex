#!/bin/bash
# ESO spectra, TESS cutouts, Gaia DR4 single speeds, 2MASS
export PY=${PY:-python3};mkdir -p d/eso
xargs -a eso.txt -P 5 -I{} curl -sL "https://dataportal.eso.org/dataPortal/file/{}" -o "d/eso/{}.fits"
bash get.sh tic 36.06607 -19.96845 4 30 97 107 108
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 5130124515637263232" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic.EPOCH_PARAMETERS_RVS_SINGLE
