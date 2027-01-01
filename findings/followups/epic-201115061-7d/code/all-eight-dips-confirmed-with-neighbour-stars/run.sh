#!/bin/bash
# about 2 minutes on 8 cores; needs numpy, scipy, astropy. near.py (already run: near.txt) lists the neighbour stars.
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY cache.py > cache.txt && $PY base.py > base.txt && $PY main.py > main.txt
for w in phase blind near early ephem; do $PY tests.py $w > t_$w.txt; done
$PY where.py | sort -u > where.txt
