#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 12 minutes
export OPENBLAS_NUM_THREADS=1
python3 coh.py axj 176.870 200.844 15 > coh_axj.txt; python3 coh.py igr 200.844 176.870 15 > coh_igr.txt
for n in igr axj; do python3 tests.py $n > tests_$n.txt; done
python3 halves.py > halves.txt; python3 stack.py b > stack.txt
