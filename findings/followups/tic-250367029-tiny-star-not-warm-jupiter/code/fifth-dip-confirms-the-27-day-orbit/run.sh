#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 10 minutes
export OPENBLAS_NUM_THREADS=1
for x in lc share peek comp star sp orb; do python3 $x.py > $x.txt; done
python3 fit.py a > fit_a.txt; python3 fit.py star 0.140 0.020 > fit_star.txt
for x in where drift drift65 checks final; do python3 $x.py > $x.txt; done
