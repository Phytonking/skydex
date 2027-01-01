#!/bin/bash
# the two public XMM-Newton photon lists (HEASARC copy on AWS) and the place of the telescope around the Earth (JPL Horizons)
mkdir -p d; B=https://nasa-heasarc.s3.amazonaws.com/xmm/data/rev0
curl -s $B/0679380301/PPS/P0679380301PNS003TIEVLI0000.FTZ | gunzip > d/igr.fits; curl -s $B/0651450101/PPS/P0651450101PNS003TIEVLI0000.FTZ | gunzip > d/axj.fits
h(){ curl -s -G https://ssd.jpl.nasa.gov/api/horizons.api --data-urlencode "format=text" --data-urlencode "COMMAND='-125989'" --data-urlencode "CENTER='500@399'" --data-urlencode "EPHEM_TYPE=VECTORS" --data-urlencode "START_TIME='$1'" --data-urlencode "STOP_TIME='$2'" --data-urlencode "STEP_SIZE='5m'" --data-urlencode "REF_PLANE=FRAME" --data-urlencode "VEC_TABLE=1" --data-urlencode "CSV_FORMAT=YES" --data-urlencode "OUT_UNITS=KM-S" > d/hz_$3.txt; }
h 2011-Sep-23 2011-Sep-25 igr; h 2011-Mar-17 2011-Mar-19 axj
