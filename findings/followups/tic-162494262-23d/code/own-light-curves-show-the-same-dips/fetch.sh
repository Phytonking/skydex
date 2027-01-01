#!/bin/bash
# TESS cutouts (MAST); stars.csv (Gaia DR4) is attached. Sector 78 is fetched too but is empty: the star is off the chip
mkdir -p d; bash get.sh w 242.188588 52.834354 15
