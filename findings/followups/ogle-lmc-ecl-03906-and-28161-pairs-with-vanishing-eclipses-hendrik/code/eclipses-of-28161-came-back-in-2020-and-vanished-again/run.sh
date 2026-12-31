#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, some minutes
export OPENBLAS_NUM_THREADS=1
python3 two.py 28161 03906 > two.txt; python3 a3906.py > a3906.txt; python3 lc28.py; python3 dip2.py > dip2.txt; python3 fold2.py 28161 9 > fold2.txt; python3 wrong.py > wrong.txt
python3 tilt.py; python3 tilt2.py > tilt2.txt; python3 fore.py > fore.txt; python3 clock1.py > clock1.txt
python3 macho28.py > macho28.txt; python3 m3.py > m3.txt; python3 plot.py > sizes.txt
