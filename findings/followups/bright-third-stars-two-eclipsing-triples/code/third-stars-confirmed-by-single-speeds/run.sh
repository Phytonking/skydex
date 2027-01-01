#!/bin/bash
# after fetch.sh; about 3 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY wide.py > wide.txt; $PY wide2.py > wide2.txt; $PY ctrl.py > ctrl.txt; $PY halves.py > halves.txt
(echo "== TIC 259168350"; $PY side.py wide .231 .0001; echo "== TIC 199632809"; $PY side.py wide2 .056 4.0) > side.txt
$PY faint.py > faint.txt; $PY limit.py > limit.txt; $PY chart_data.py > chart.txt
