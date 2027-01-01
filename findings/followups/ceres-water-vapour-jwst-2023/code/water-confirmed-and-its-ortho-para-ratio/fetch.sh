#!/bin/bash
# Webb cubes of Ceres, Pallas and Hygiea (programme 1244, MAST) and the HITRAN water lines
mkdir -p d; U=https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/
get(){ [ -s d/$1 ] || curl -sL -m 560 -o d/$1 "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/$1"; }; export -f get
(for o in 001 005 006; do for e in 1 2 3; do echo jw01244${o}001_03101_0000${e}_nrs2_s3d.fits; done; done
for b in medium long; do for o in 022_t001 012_t008 023_t002 024_t003; do echo jw01244-o${o}_miri_ch1-${b}_s3d.fits; done; done) | xargs -P 5 -I{} bash -c 'get {}'
curl -s -m 100 -o d/h2o_26.txt "https://hitran.org/lbl/api?iso_ids_list=1&numin=3500&numax=4000"
curl -s -m 100 -o d/h2o_63.txt "https://hitran.org/lbl/api?iso_ids_list=1&numin=1300&numax=1900"
