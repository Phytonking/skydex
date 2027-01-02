#!/bin/bash
# TESS cutouts (MAST) of TIC 198487336 and ten neighbour pairs; Gaia DR4 single passes, speeds and listed curved path (ESA); 64 neighbour stars
export PY=${PY:-python3};ID=1691722957162638464;mkdir -p d/tic
bash get.sh tic 195.160512 74.579748 14 15 20 40 41 47 48 74 75
while read n r e;do bash get.sh $n $r $e 15 20 40 41 47 48 74 75;done <<X
c1 182.466567 75.130567
c2 205.435163 74.320291
c3 187.102538 74.235434
c4 202.291789 76.936497
c5 198.940691 76.519120
c6 173.229999 78.320336
c7 201.016951 75.318799
c8 199.693255 71.673870
c9 214.074219 76.211031
c0 190.229868 72.400515
X
for l in "EPOCH_ASTROMETRY EPOCH_ASTROMETRY_X" "EPOCH_PARAMETERS_RVS_SINGLE single";do set -- $l;curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic/$2.csv;done
$PY tap.py acc.csv "SELECT source_id,solution_type,significance,parallax,parallax_error,acceleration_ra,acceleration_ra_error,acceleration_dec,acceleration_dec_error FROM gaiadr4.nss_acceleration_astro WHERE source_id=$ID"
$PY tap.py actl.csv "SELECT TOP 64 source_id,phot_g_mean_mag,DISTANCE(POINT(ra,dec),POINT(195.1605,74.5797)) AS dist FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(195.1605,74.5797,2.0)) AND phot_g_mean_mag BETWEEN 12.2 AND 13.0 AND ruwe<1.4 ORDER BY dist"
$PY nbget.py
