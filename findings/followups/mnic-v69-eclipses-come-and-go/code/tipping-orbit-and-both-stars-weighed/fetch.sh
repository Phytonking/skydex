#!/bin/bash
# TESS cutouts of eight sectors (MAST); Gaia DR4 field stars and epoch data (ESA); tables of the entry
PY=${PY:-python3};mkdir -p d/tc entry;ID=2198515972683388928
$PY tap.py field.csv "SELECT source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(334.899026,57.385713,0.055)) AND phot_g_mean_mag<17.5"
$PY tap.py src.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$ID"
get(){ curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=334.899026&dec=57.385713&x=11&y=11&sector=$1" -o d/tc/$1.zip;$PY -m zipfile -e d/tc/$1.zip d/tc/$1; }
for s in 16 17 56 57;do get $s & done;wait;for s in 76 77 83 84;do get $s & done;wait
for t in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PARAMETERS_RVS_DOUBLE;do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode "RETRIEVAL_TYPE=$t" -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$t.csv;done
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/rvs.zip
for f in depth_per_season.csv tess_light_curve.csv eclipse_points.csv tess_eclipse_times.csv plates.csv;do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/mnic-v69-eclipses-come-and-go/$f -o entry/$f;done
