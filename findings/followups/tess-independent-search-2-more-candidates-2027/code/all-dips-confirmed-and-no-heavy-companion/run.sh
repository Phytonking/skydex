#!/bin/bash
# needs numpy, scipy, astropy, requests; 5 cores, about 4 minutes. Star a is TIC 403992654, star b is TIC 155169961
export OPENBLAS_NUM_THREADS=1
for s in a b; do export STAR=$s; for x in lc dips blind blind2 phase size where rv; do python3 $x.py > ${x}_$s.txt; done; done
