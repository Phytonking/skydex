#!/bin/bash
# after fetch.sh; about 25 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY btpl.py > btpl.txt 2>/dev/null;$PY dk.py > dk.txt;$PY grid.py > grid.txt;$PY temp.py > temp.txt;$PY split.py > split.txt
$PY check.py plant > plant.txt;$PY check.py boot > boot.txt;$PY sizes.py > sizes.txt;$PY tides.py > tides.txt;$PY lines.py > lines.txt
