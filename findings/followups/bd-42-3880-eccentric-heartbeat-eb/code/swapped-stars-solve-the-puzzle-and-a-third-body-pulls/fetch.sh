#!/bin/bash
# TESS cutouts (MAST); Gaia DR4 single-visit speeds of both stars of BD+42 3880 and its listed curved path (ESA). The 40 control pairs are fetched by sb2.py
PY=${PY:-python3};mkdir -p d/tc d/bd;ID=2066657521752860544;RA=312.47464436;DE=42.83711503
for s in 41 55 56 75 76 82 83;do (curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$RA&dec=$DE&x=11&y=11&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s) & done
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_DOUBLE -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/bd/double.csv
$PY tap.py curved.csv "SELECT source_id,solution_type,significance,parallax,parallax_error,acceleration_ra,acceleration_ra_error,acceleration_dec,acceleration_dec_error FROM gaiadr4.nss_acceleration_astro WHERE source_id=$ID"
wait
