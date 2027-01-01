#!/bin/bash
# TESS cutouts (MAST), Gaia DR4 stars and their visits (ESA). Sector 8 is fetched too but the star is off the chip
mkdir -p d/ep; bash get.sh a 117.6801597 -28.3216591 13; bash get.sh b 153.6735951 -55.3793497 13
for s in "a 117.6801597 -28.3216591" "b 153.6735951 -55.3793497"; do set -- $s; python3 tap.py d/field_$1.csv "SELECT source_id,ra,dec,pmra,pmdec,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$2,$3,0.04)) AND phot_g_mean_mag<18.5"; done
for i in $(grep -o "'5[0-9]\{18\}'" gaia.py | tr -d "'" | sort -u); do curl -sG -m 100 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $i" -o d/ep/$i.csv; done
