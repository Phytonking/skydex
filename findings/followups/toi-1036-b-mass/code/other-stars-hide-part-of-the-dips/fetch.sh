#!/bin/bash
# the entry's velocities and TESS cutouts (MAST); stars.csv (Gaia DR4) is attached
mkdir -p d entry; curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-1036-b-mass/harps_velocities.csv -o entry/v.csv
bash get.sh t 157.867112 -42.240448 11
