#!/bin/bash
# TESS cutouts (MAST), Gaia DR4 stars and single-visit speeds (ESA). Sector 41 of star a is fetched too, but the star is off the chip there
mkdir -p d; bash get.sh a 289.2712037 26.0983811 15; bash get.sh b 346.0558151 44.0921460 15
for s in "a 289.2712037 26.0983811 2024153357174936832" "b 346.0558151 44.0921460 1934912969058484992"; do set -- $s; python3 tap.py d/field_$1.csv "SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$2,$3,0.045)) AND phot_g_mean_mag<17.5"
curl -sG -m 60 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE --data-urlencode "ID=Gaia DR4 $4" -o d/rv_$1.csv; done
