#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 8 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc dips blind blind2 phase size where rv shuf; do python3 $x.py > $x.txt; done
