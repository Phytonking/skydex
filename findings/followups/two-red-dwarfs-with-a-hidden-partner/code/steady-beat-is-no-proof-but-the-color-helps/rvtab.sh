#!/bin/bash
# DESI DR1 speeds of single exposures for the sky patches of the seven stars
V=https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/rv_output/240521/healpix;mkdir -p d/rv
for a in "sv2 dark 5628" "sv2 bright 5628" "main bright 5628" "main bright 32276" "main dark 32276" "main bright 5944" "main dark 5944" "sv3 dark 10159" "sv3 backup 10159" "sv1 other 10159" "sv2 dark 11158" "main bright 11158" "main backup 11158" "main bright 23202" "main dark 23202" "main bright 27537" "main dark 27537" ;do set -- $a;echo "$V/$1/$2/$(($3/100))/$3/rvtab_spectra-$1-$2-$3.fits d/rv/$1-$2-$3.fits";done | xargs -P 6 -L 1 bash -c 'curl -sf -m 110 "$0" -o "$1"'
