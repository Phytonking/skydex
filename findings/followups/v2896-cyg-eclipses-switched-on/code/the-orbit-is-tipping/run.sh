#!/bin/bash
# after fetch.sh; about 10 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY lc.py > lc.txt;$PY tilt.py > tilt.txt;$PY rate.py > rate.txt;$PY subset.py > subset.txt;$PY gph.py > gph.txt;$PY gfit.py > gfit.txt;$PY sims.py > sims.txt
$PY sims2.py light > sims2.txt;$PY sims2.py tilt >> sims2.txt
