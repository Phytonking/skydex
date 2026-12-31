#!/bin/bash
# get.sh name ra dec size : TESS cutouts of all sectors
for s in $(curl -s -m 30 "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=$2&dec=$3" | grep -o '"sector": *"[0-9]*"' | grep -o '[0-9]*'); do echo $((10#$s)); done | xargs -P 6 -I{} bash -c 'curl -sL -m 110 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra='$2'&dec='$3'&y='$4'&x='$4'&sector={}" -o d/tc_'$1'_{}.zip; mkdir -p d/tc_'$1'_{}; python3 -m zipfile -e d/tc_'$1'_{}.zip d/tc_'$1'_{}'
