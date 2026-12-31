#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 2 minutes
export OPENBLAS_NUM_THREADS=1
python3 lc.py > lc.txt; python3 orb.py > orb.txt; python3 chk.py > chk.txt; python3 stars.py > stars.txt; python3 plot.py > plot.txt
