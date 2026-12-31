#!/bin/bash
# needs numpy, astropy; 9 cores, some minutes
export OPENBLAS_NUM_THREADS=1
python3 lc.py > lc.txt; python3 dip.py > dip.txt; python3 real.py > real.txt; python3 blind.py spoc qlp > blind.txt; python3 more.py > more.txt; python3 pos.py > pos.txt; python3 plot.py > plot.txt
