#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 12 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc share; do python3 $x.py > $x.txt; done
python3 fit.py small 2 900 > fit_free.txt; python3 fit.py small 2 900 0.58 0.07 > fit_star.txt; python3 fit.py large 2 900 0.58 0.07 > fit_wide.txt
for x in robust checks parity rv mass fold; do python3 $x.py > $x.txt; done
