#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, some minutes
export OPENBLAS_NUM_THREADS=1
python3 per06.py > per06.txt; python3 trk.py > trk.txt
python3 orb06.py 0 180; python3 alt.py > alt.txt; python3 boot6.py > boot6.txt; python3 dep6.py > dep6.txt
python3 unseen.py > unseen.txt; python3 plantT.py > plantT.txt; python3 joint6.py > joint6.txt; python3 plot.py > depth06.txt
python3 o17.py > o17.txt; python3 c17.py > c17.txt; python3 f17.py > f17.txt
