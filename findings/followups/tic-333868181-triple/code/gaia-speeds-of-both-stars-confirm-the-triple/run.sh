#!/bin/bash
# after fetch.sh; needs gcc, numpy, scipy, pandas, astropy; about 3 minutes with 8 processes
# c_again.csv (from spec.py) and c_joint.csv (from joint.py) feed each other, so first versions are attached
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
gcc -O3 -march=native -ffast-math -fno-finite-math-only -shared -fPIC three.c -o libthree.so -lm
for x in times predict joint spec centre third;do $PY $x.py > $x.txt;done
