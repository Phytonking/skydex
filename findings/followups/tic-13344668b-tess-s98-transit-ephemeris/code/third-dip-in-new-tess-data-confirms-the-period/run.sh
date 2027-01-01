#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 6 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc share blind fit3 long plant where clockfit fer orb joint plot; do python3 $x.py > $x.txt; done
