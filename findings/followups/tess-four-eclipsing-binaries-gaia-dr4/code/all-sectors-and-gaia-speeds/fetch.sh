#!/bin/bash
# TESS cutouts of every sector (MAST) and Gaia DR4 single speeds and brightness (ESA) for the four stars
export PY=${PY:-python3};mkdir -p d
while read n i r e;do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=$r&dec=$e" -o d/$n.sec
for t in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE;do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $i" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$t -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$n.$t;done;done < stars.txt
bash getall.sh
