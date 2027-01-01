#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 12 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc share own ca; do python3 $x.py > $x.txt; done
python3 fit.py small 2 500 > fit_free.txt; python3 fit.py small 2 500 1.06 0.16 > fit_star.txt
for x in robust checks parity rv ecc spin mass fold; do python3 $x.py > $x.txt; done
