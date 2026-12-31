#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 10 minutes
export OPENBLAS_NUM_THREADS=1
python3 lc.py b; python3 phot.py > phot.txt; python3 pboot.py > pboot.txt
python3 rv.py > rv.txt; python3 rv.py boot > rvboot.txt; python3 rv.py ctl > rvctl.txt; python3 clock.py > clock.txt; python3 sep.py > sep.txt
python3 free2.py real > free2_real.txt; python3 free2.py sim > free2_sim.txt; python3 extra.py > extra.txt
