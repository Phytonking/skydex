#!/bin/bash
# Gaia DR4 speeds, spectra, positions; official 2-minute TESS light; tables of the finding
mkdir -p d entry;S=2275274734832938624
g(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $S" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$2;}
for t in EPOCH_PARAMETERS_RVS_SINGLE EPOCH_PARAMETERS_RVS_DOUBLE;do g $t a.$t;done
g EPOCH_SPECTRUM_RVS a.sp.zip;g EPOCH_ASTROMETRY EPOCH_ASTROMETRY_a.csv
for f in eclipses forecast draws0 draws1;do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-333868181-triple/$f.csv -o entry/$f.csv;done
# sectors without a 2-minute file give nothing
xargs -P 8 -L1 sh -c 's=${0#*-s};curl -sf -m 60 https://stpubdata.s3.amazonaws.com/tess/public/tid/s$s/0000/0003/3386/8181/tess$0-0000000333868181-$1-s_lc.fits -o d/s$s.fits' < spoc.txt
