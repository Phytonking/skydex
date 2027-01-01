#!/bin/bash
# Brightness readings (Minor Planet Center) with distances (JPL Horizons), TESS curves of Pal et al. 2020, the entry's tables
PY=${PY:-python3}; mkdir -p d entry; U=https://archive.konkoly.hu/pub/tssys/dr1/lightcurves_spectra
for f in pairs.csv berdyayev_tess.csv; do curl -s -o entry/$f https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/berdyayev-and-17-hidden-asteroid-pairs/$f; done
L="4184 16659 47399 115170 16675 15027 35120 16627 20967 12120 31472 81152 41753 98530 27543 43540 6562"
$PY mpc.py $L
for n in $L $(tail -n +2 ctl.csv | cut -d, -f1); do curl -s -m 60 -o d/$n.lc $U/$n.lc; done
