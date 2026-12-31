#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 5 minutes
export OPENBLAS_NUM_THREADS=1
python3 lc.py a > lc.txt; python3 s12.py > s12.txt; python3 phot.py > phot.txt; python3 pboot.py > pboot.txt; python3 var.py > var.txt; python3 mass.py > mass.txt
python3 sb.py -.10559 .5529 > sb.txt; python3 rv.py > rv.txt; python3 rv.py boot > rvboot.txt; python3 rv.py ctl > rvctl.txt; python3 fixk.py > fixk.txt; python3 plot.py
