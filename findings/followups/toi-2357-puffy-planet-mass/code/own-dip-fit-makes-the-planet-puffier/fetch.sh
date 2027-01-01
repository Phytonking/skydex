#!/bin/bash
# the entry's table, 30 HARPS spectra (ESO, 152 MB), TESS cutouts (MAST)
mkdir -p d/h entry; curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-2357-puffy-planet-mass/spectra.csv -o entry/spectra.csv
tail -n +2 entry/spectra.csv | cut -d, -f2 | xargs -P 5 -I{} curl -sL -m 300 https://dataportal.eso.org/dataPortal/file/{} -o d/h/{}.fits
(echo dp_id,instrument_name,snr,t_min; tail -n +2 entry/spectra.csv | awk -F, '{printf "%s,HARPS,%s,%.5f\n",$2,$5,$4-2400000.5}') > obs1.csv
bash get.sh t 197.200539 -31.499465 11
