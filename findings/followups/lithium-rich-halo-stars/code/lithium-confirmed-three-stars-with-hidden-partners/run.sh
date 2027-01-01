#!/bin/bash
# after fetch.sh
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY lines.py; $PY comp.py > comp.txt; $PY sodium.py > sodium.txt; $PY others.py > others.txt; $PY one.py > one.txt
$PY rate.py > rate.txt; $PY rv.py > rv.txt; $PY wob.py > wob.txt; $PY wob2.py 1216175519498079872 > wob2.txt
for t in 1483103545054564736 1479793461002858368; do $PY wob2.py $t; done >> wob2.txt
$PY pm.py > pm.txt; $PY heavy.py > heavy.txt
