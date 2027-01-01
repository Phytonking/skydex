#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 5 minutes
export OPENBLAS_NUM_THREADS=1
for x in spd beat own ca act ca2 gp dips spin quiet; do python3 $x.py > $x.txt; done
