#!/bin/bash
# after fetch.sh; about 8 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY two.py > two.txt; $PY tpltest.py > tpltest.txt; $PY boot.py boot > boot.txt; $PY boot.py ctrl > bctrl.txt; $PY one.py > one.txt
$PY ecl.py > ecl.txt; $PY shape.py > shape.txt; $PY joint3.py > joint3.txt
$PY dyn.py outer > outer.txt; $PY dyn.py sim; $PY dread.py > dread.txt; $PY fore.py pull > fpull.txt; $PY fore.py light > flight.txt
