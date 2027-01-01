#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 6 minutes
export OPENBLAS_NUM_THREADS=1
python3 nb.py > nb.txt; python3 rv3.py > rv3.txt; for x in part clock shuf sim boot boot4; do python3 rvctl.py $x > c_$x.txt; done
python3 tess3.py > tess3.txt; python3 bright.py > bright.txt; python3 plot.py > plot.txt
