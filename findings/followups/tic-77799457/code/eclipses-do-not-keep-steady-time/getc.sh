#!/bin/bash
# small cutouts of nearby eclipsing stars (control of the clocks)
awk -F, 'NR>1{print NR-1,$5,$6}' d/eb.csv | head -24 | while read i r e; do for s in 12 39 65 103; do echo $i $r $e $s; done; done | xargs -P 9 -L 1 bash -c 'mkdir -p d/c_$0_$3; curl -sL -m 60 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$1&dec=$2&y=7&x=7&sector=$3" -o d/c_$0_$3.zip; python3 -m zipfile -e d/c_$0_$3.zip d/c_$0_$3 2>/dev/null; rm -f d/c_$0_$3.zip'
