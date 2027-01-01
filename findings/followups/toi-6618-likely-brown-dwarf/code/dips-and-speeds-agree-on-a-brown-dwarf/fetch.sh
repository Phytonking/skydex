#!/bin/bash
# the entry's speeds, 12 FEROS spectra (ESO), TESS cutouts (MAST); gaia_rv.csv and stars.csv (Gaia DR4) are attached
mkdir -p d/f entry; for f in eso_velocities; do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-6618-likely-brown-dwarf/$f.csv -o entry/$f.csv; done
tail -n +2 entry/eso_velocities.csv | cut -d, -f2 | xargs -P 4 -I{} curl -sL -m 200 https://dataportal.eso.org/dataPortal/file/{} -o d/f/{}.fits
bash get.sh 6618 84.885928 -59.005736 11
