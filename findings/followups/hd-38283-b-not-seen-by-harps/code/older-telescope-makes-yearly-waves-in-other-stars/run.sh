#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 3 minutes after the download
export OPENBLAS_NUM_THREADS=1 PYTHONWARNINGS=ignore
python3 own.py h > own_h.txt; python3 year.py > year.txt; python3 hide.py > hide.txt
