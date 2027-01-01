#!/bin/bash
# LAMOST DR12 spectra by obsid
mkdir -p d/lam; get(){ [ -s d/lam/$1.fits.gz ] || curl -sL -m 60 -o d/lam/$1.fits.gz https://www.lamost.org/dr12/v2.0/spectrum/fits/$1; }; export -f get
(echo 1046711178; tail -n +2 entry/lamost_dr12_12twins_metrics.csv | cut -d, -f1; seq 1046711001 1046711250) | xargs -P 8 -I{} bash -c 'get {}'
