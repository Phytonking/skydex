#!/bin/bash
# TESS cutouts of four sectors (MAST); Gaia DR4 field stars, spectra and brightness (ESA); ZTF light curves (IRSA); tables of the entry
PY=${PY:-python3};mkdir -p d/tc d/rvs entry;ID=278293986493660672;RA=69.014014;DE=57.425752
$PY tap.py field.csv "SELECT source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE($RA,$DE,0.055)) AND phot_g_mean_mag<17.5" &
get(){ curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$RA&dec=$DE&x=11&y=11&sector=$1" -o d/tc/$1.zip;$PY -m zipfile -e d/tc/$1.zip d/tc/$1; }
for s in 19 59 73 86;do get $s & done
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2; }
gd EPOCH_PHOTOMETRY phot.csv & gd EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PARAMETERS_RVS_SINGLE.csv & (gd EPOCH_SPECTRUM_RVS rvs.zip;$PY -m zipfile -e d/rvs.zip d/rvs) &
curl -s -m 100 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20$RA%20$DE%200.0005&BANDNAME=g,r,i&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o d/ztf.csv &
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/theia-1040-eclipsing-triple-tilted-orbits/gaia_transits.csv -o entry/gaia_transits.csv
wait
