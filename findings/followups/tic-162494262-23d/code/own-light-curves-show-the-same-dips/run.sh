#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 12 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc dips blind shuffle size bump shuffle2 place; do python3 $x.py > $x.txt; done
