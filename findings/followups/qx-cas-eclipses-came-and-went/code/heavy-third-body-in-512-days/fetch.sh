#!/bin/bash
# TESS cutouts (MAST); Gaia DR4 positions, spectra and listed orbit of QX Cas; positions of up to 60 stars nearby (ESA)
PY=${PY:-python3};mkdir -p d/tc d/qx/rvs d/ac;ID=2011888476756645504;RA=359.679817;DE=61.160984
for s in 18 24 57 58 77 78 84 85;do (curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$RA&dec=$DE&x=11&y=11&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s) & done
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/qx/$2; }
gd EPOCH_ASTROMETRY EPOCH_ASTROMETRY_X.csv & gd EPOCH_PARAMETERS_RVS_SINGLE single.csv & (gd EPOCH_SPECTRUM_RVS rvs.zip;$PY -m zipfile -e d/qx/rvs.zip d/qx/rvs) &
$PY tap.py nss.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=$ID"
$PY tap.py actl.csv "SELECT TOP 61 source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,DISTANCE(POINT(ra,dec),POINT($RA,$DE)) AS dist FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE($RA,$DE,2.0)) AND phot_g_mean_mag BETWEEN 9.2 AND 10.9 ORDER BY dist"
$PY nbget.py
wait
