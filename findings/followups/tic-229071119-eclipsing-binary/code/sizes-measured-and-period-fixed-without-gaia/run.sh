#!/bin/bash
# after fetch.sh; about 4 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY lc.py;$PY rvd.py > rvd.txt;$PY times.py > times.txt;$PY s29.py > s29.txt;$PY kcheck.py > kcheck.txt;$PY geo.py 750 > geo.txt;$PY size.py > size.txt
