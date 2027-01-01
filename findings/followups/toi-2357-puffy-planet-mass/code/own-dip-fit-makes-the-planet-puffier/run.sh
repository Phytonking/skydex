#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 10 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc own ca; do python3 $x.py > $x.txt; done
python3 fit.py small 2 1500 > fit_free.txt; python3 fit.py small 2 1500 0.353 0.047 > fit_star.txt; python3 fit.py large 2 1500 0.353 0.047 > fit_wide.txt
for x in checks robust rv mass fold; do python3 $x.py > $x.txt; done
