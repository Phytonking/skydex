#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 12 minutes
export OPENBLAS_NUM_THREADS=1
for x in star lc share fer orb blend; do python3 $x.py > $x.txt; done
python3 fit.py small 2 700 > fit_free.txt; python3 fit.py large 2 700 > fit_wide.txt; python3 fit.py small 2 620 0.30 0.04 > fit_star.txt
for x in checks final; do python3 $x.py > $x.txt; done
