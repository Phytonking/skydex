#!/bin/bash
# needs numpy, scipy, astropy; about 20 minutes
export OPENBLAS_NUM_THREADS=1; python3 star.py > star.txt
for s in 3185 2526; do export STAR=$s; for x in lc share own plant rv; do python3 $x.py > $x$s.txt; done; done
STAR=3185 python3 fit.py small 2 900 0.137 0.018 > fit_3185_star.txt; STAR=2526 python3 fit.py small 2 900 > fit_2526_free.txt; STAR=2526 python3 fit.py small 2 900 0.458 0.055 > fit_2526_star.txt
for s in 3185 2526; do export STAR=$s; for x in grid robust checks mass fold; do python3 $x.py > $x$s.txt; done; done
