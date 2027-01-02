#!/bin/bash
# the finding's ATLAS table and eclipse times; TESS cutouts; ZTF and ASAS-SN light of the star
export PY=${PY:-python3};mkdir -p d entry;B=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-328034754-disappearing-eclipses
for f in data/lightcurves/atlas_clean_primary_part1.csv data/lightcurves/atlas_clean_primary_part2.csv tables/table_4_timings.csv;do curl -s $B/$f -o entry/$(basename $f);done
curl -s "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=331.381375&dec=55.568" -o d/tic.sec;bash getall.sh
for b in g r;do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+331.381375+55.568+0.0006&BANDNAME=$b&FORMAT=csv" -o d/ztf_$b.csv;done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%202197919242798692736/lc?format=csv" -o d/asas.csv
