#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 3 minutes after the download
export OPENBLAS_NUM_THREADS=1 PYTHONWARNINGS=ignore
python3 own.py h > own_h.txt; python3 own.py e > own_e.txt; python3 fit.py > fit.txt
for x in wrong size act act2 years nospot plot; do python3 $x.py > $x.txt; done
