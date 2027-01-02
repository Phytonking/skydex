#!/bin/bash
# TESS cutouts of nine sectors (MAST); Gaia DR4 spectra and brightness (ESA); tables of the entry
PY=${PY:-python3};mkdir -p d/tc d/rvs entry;ID=429386885825012608;RA=0.086010;DE=60.995304
get(){ curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$RA&dec=$DE&x=11&y=11&sector=$1" -o d/tc/$1.zip;$PY -m zipfile -e d/tc/$1.zip d/tc/$1; }
for s in 17 18 24 57 58;do get $s & done;wait;for s in 77 78 84 85;do get $s & done
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2; }
gd EPOCH_PHOTOMETRY phot.csv & gd EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PARAMETERS_RVS_SINGLE.csv & (gd EPOCH_SPECTRUM_RVS rvs.zip;$PY -m zipfile -e d/rvs.zip d/rvs) &
for f in tess_eclipse_times gaia_dr4_values;do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/v0654-cas-eclipses-switched-on/$f.csv -o entry/$f.csv;done
wait
