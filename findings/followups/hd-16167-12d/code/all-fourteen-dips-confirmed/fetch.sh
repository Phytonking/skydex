#!/bin/bash
# TESS cutouts (MAST), Gaia DR4 stars and single-visit speeds (ESA)
mkdir -p d; bash get.sh a 38.655164 -38.827189 15
python3 tap.py d/field_a.csv "SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe,radial_velocity FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',38.655164,-38.827189,0.045)) AND phot_g_mean_mag<17.5"
curl -sG -m 60 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE --data-urlencode "ID=Gaia DR4 4953007726571844352" -o d/rv_a.csv
