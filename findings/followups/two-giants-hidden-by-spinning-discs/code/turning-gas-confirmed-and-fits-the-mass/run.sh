#!/bin/bash
# needs numpy, scipy; 9 cores, about 2 minutes. Star A is the 392-day star, star B the 299-day star
export OPENBLAS_NUM_THREADS=1
for x in orb gas light zero disc spin; do python3 $x.py > $x.txt; done
