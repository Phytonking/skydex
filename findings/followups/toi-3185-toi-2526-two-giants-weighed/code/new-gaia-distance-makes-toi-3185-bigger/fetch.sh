#!/bin/bash
# the entry's table, 41 HARPS spectra (ESO), TESS cutouts (MAST); stars*.csv (Gaia DR4) are attached
mkdir -p d/h entry; curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-3185-toi-2526-two-giants-weighed/spectra.csv -o entry/spectra.csv
tail -n +2 entry/spectra.csv | cut -d, -f2 | xargs -P 5 -I{} curl -sL -m 300 https://dataportal.eso.org/dataPortal/file/{} -o d/h/{}.fits
bash get.sh 3185 200.003563 -47.707563 11; bash get.sh 2526 270.134849 -65.613808 11
