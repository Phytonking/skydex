#!/bin/bash
# needs numpy, scipy, astropy, requests; 9 cores, about 2 minutes
export OPENBLAS_NUM_THREADS=1
for x in s8 gaia tess checks plant final; do python3 $x.py > $x.txt; done
