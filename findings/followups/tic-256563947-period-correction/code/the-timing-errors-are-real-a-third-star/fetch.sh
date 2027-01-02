#!/bin/bash
# TESS cutouts (MAST) of TIC 256563947 and four neighbour pairs; Gaia DR4 single passes, speeds and listed curved path (ESA); neighbour stars
export PY=${PY:-python3};ID=2247356107380923776;mkdir -p d/tic
bash get.sh tic 299.8352411 64.2798394 $(cat sec.txt)
while read n r e;do bash get.sh $n $r $e 14 16 18 22 25 41 48 52 56 60 74 78 82 85;done <<X
k1 292.413842 65.736467
k2 299.421283 60.673830
k3 301.610686 61.745606
k4 306.974381 63.414883
X
for l in "EPOCH_ASTROMETRY EPOCH_ASTROMETRY_X" "EPOCH_PARAMETERS_RVS_SINGLE single";do set -- $l;curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic/$2.csv;done
$PY tap.py acc.csv "SELECT source_id,solution_type,significance,parallax,parallax_error,acceleration_ra,acceleration_ra_error,acceleration_dec,acceleration_dec_error,derivative_acceleration_ra,derivative_acceleration_ra_error,derivative_acceleration_dec,derivative_acceleration_dec_error FROM gaiadr4.nss_acceleration_astro WHERE source_id=$ID"
$PY tap.py actl.csv "SELECT TOP 50 source_id,phot_g_mean_mag,DISTANCE(POINT(ra,dec),POINT(299.8351,64.2798)) AS dist FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(299.8351,64.2798,1.0)) AND phot_g_mean_mag BETWEEN 12.3 AND 13.2 AND ruwe<1.4 ORDER BY dist"
$PY nbget.py
