#!/bin/bash
# TESS cutouts of four sectors (MAST); Gaia DR4 field stars (ESA); tables of the entry
PY=${PY:-python3};mkdir -p d/tc entry
$PY tap.py field.csv "SELECT source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(101.745131,1.326193,0.055)) AND phot_g_mean_mag<17.5"
for s in 6 33 87 111;do curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=101.745131&dec=1.326193&x=11&y=11&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s;done
for f in depth_per_season.csv tess_light_curves.csv;do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/v507-mon-fading-eclipses/$f -o entry/$f;done
