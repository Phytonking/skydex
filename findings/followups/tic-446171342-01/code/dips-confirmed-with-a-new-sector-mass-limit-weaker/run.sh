#!/bin/bash
# after fetch.sh; needs numpy, scipy, astropy, requests; 9 cores, about 8 minutes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
for x in lc dips blind phase clockfit second scene size ztf rv shuf; do $PY -W ignore $x.py > $x.txt; done
