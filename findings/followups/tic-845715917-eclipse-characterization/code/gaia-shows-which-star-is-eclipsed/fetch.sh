#!/bin/bash
# TESS cutouts (MAST) and Gaia DR4 tables and single passes (ESA) for the group around TIC 845715917
export PY=${PY:-python3};mkdir -p d
bash get.sh tic 149.962843 -66.075569 10 11 36 37 38 63 64 90
g(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $1" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$2 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$1.$3; }
for i in 5245835160846589440 5245835160855110016;do g $i EPOCH_PHOTOMETRY EPOCH_PHOTOMETRY;g $i EPOCH_PHOTOMETRY_CCD CCD;g $i EPOCH_ASTROMETRY EPOCH_ASTROMETRY;done
$PY tap.py near.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,parallax_error,pmra,pmdec,ruwe,phot_variable_flag,radial_velocity,radial_velocity_error,DISTANCE(POINT(149.962843,-66.075569),POINT(ra,dec))*3600 AS sep FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(149.962843,-66.075569,0.0125)) ORDER BY sep"
$PY tap.py wide.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,parallax_error,pmra,pmdec,ruwe FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(149.962843,-66.075569,0.5)) AND phot_g_mean_mag<16"
