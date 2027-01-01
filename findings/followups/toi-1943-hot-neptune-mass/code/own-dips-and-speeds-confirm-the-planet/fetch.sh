#!/bin/bash
# the entry's table, 29 HARPS spectra (ESO, 146 MB), TESS cutouts (MAST); stars.csv (Gaia DR4) is attached
mkdir -p d/h entry; curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-1943-hot-neptune-mass/spectra.csv -o entry/spectra.csv
tail -n +2 entry/spectra.csv | cut -d, -f2 | xargs -P 5 -I{} curl -sL -m 300 https://dataportal.eso.org/dataPortal/file/{} -o d/h/{}.fits
(echo dp_id,instrument_name,snr,t_min; tail -n +2 entry/spectra.csv | awk -F, '{printf "%s,HARPS,%s,%.5f\n",$2,$5,$4-2400000.5}') > obs1.csv
bash get.sh t 183.704005 -63.086731 11
