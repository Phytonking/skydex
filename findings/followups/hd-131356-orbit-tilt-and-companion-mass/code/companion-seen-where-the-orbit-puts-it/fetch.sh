#!/bin/bash
# Gaia DR4 positions, speeds and brightness of EN TrA (ESA); nights of the interferometer (ESO archive)
mkdir -p d
for t in EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PHOTOMETRY; do curl -sL -m 60 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 5800150374599578496" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=$t -o d/$t; done
curl -s -m 60 -G "https://archive.eso.org/tap_obs/sync" --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" --data-urlencode "MAXREC=3000" --data-urlencode "QUERY=SELECT object,mjd_obs,prog_id,dp_cat FROM dbo.raw WHERE instrument='PIONIER' AND prog_id LIKE '1103.D-0797%' AND CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',224.2528,-68.8397,0.05))=1" -o d/eso.csv
