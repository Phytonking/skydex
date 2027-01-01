#!/bin/bash
# 16 HARPS spectra (ESO), TESS cutouts (MAST), Gaia DR4 speeds, speeds of the entry; stars.csv and comp.csv (Gaia DR4) are attached; comp.py fetches its own cutouts
mkdir -p d/f entry; for f in harps_velocities; do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-250367029-tiny-star-not-warm-jupiter/$f.csv -o entry/$f.csv; done
tail -n +2 entry/harps_velocities.csv | cut -d, -f1 > ids.txt; xargs -a ids.txt -P 4 -I{} curl -sL -m 200 https://dataportal.eso.org/dataPortal/file/{} -o d/f/{}.fits
bash get.sh w 223.731888 -50.391378 15
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 5901325716597570944" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE -o d/rvs.csv
