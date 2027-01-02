#!/bin/bash
# after fetch.sh; about 2 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY pas.py > pas.txt;$PY ccd.py > ccd.txt;$PY pairs.py > pairs.txt;$PY gaiab.py > gaiab.txt;$PY cen.py > cen.txt;$PY depth.py > depth.txt;$PY odds.py > odds.txt
