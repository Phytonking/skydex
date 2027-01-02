#!/bin/bash
# Gaia DR4 speeds of every visit, and TESS cutouts (sectors from the archive's list)
export PY=${PY:-python3};mkdir -p d
for t in EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PARAMETERS_RVS_DOUBLE;do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 2325656762797819136" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$t -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic.$t;done
curl -s "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=354.332438&dec=-31.95096" -o d/tic.sec
bash getall.sh
