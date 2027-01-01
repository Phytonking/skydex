#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 4 minutes
export OPENBLAS_NUM_THREADS=1
python3 times.py > times.txt; python3 seasons.py > seasons.txt; python3 orbit.py > orbit.txt; python3 robust.py > robust.txt
for x in rest draws plant; do python3 checks.py $x > checks_$x.txt; done
