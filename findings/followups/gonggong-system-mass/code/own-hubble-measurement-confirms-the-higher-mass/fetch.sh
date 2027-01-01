#!/bin/bash
# Hubble WFC3 frames of Gonggong and Makemake, programmes 15207 and 15500 (public, MAST). Needs obs.txt (name list).
# flc = corrected for charge loss, flt = not corrected (Gonggong only)
mkdir -p d/flc d/flt d/mk
U="https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product"
get() { [ -s "$1" ] || curl -sL --retry 4 "$U/$(basename $1)" -o "$1"; }
export -f get; export U
N=$(grep 2007OR10 obs.txt | grep -E "F350LP|F606W|F814W" | awk '{print $2}')
M=$(grep MAKEMAKE obs.txt | grep -E "F350LP|F606W|F814W" | awk '{print $2}')
(for n in $N; do echo d/flc/${n}_flc.fits; echo d/flt/${n}_flt.fits; done; for m in $M; do echo d/mk/${m}_flc.fits; done) | xargs -P 6 -I{} bash -c 'get {}'
ls d/flc | wc -l; ls d/flt | wc -l; ls d/mk | wc -l
mkdir -p entry; [ -s entry/positions.csv ] || curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/gonggong-system-mass/positions.csv -o entry/positions.csv
