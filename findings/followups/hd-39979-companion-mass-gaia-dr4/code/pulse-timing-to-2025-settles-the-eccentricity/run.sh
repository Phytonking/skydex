#!/bin/bash
# after fetch.sh; about 8 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY load.py; $PY modes.py > modes.txt; $PY joint.py > joint.txt; $PY clean.py > clean.txt; $PY mass.py > mass.txt; $PY shuffle.py > shuffle.txt
$PY direct.py fit > dfit.txt; $PY direct.py boot > dboot.txt & $PY direct.py early > dearly.txt & wait; $PY direct.py plant > dplant.txt
