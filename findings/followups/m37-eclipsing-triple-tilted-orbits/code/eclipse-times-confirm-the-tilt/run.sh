#!/bin/bash
# after fetch.sh; about 8 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY psf.py > psf.txt;$PY lc.py > lc.txt;$PY mid.py > mid.txt;$PY times.py > times.txt;$PY astro.py > astro.txt;$PY joint.py > joint.txt;$PY shift.py > shift.txt;$PY harsh.py > harsh.txt;$PY lines.py > lines.txt
$PY tap.py ebs.csv "SELECT g.source_id,g.ra,g.dec,g.phot_g_mean_mag,v.frequency,v.reference_time FROM gaiadr4.vari_eclipsing_binary AS v JOIN gaiadr4.gaia_source AS g ON g.source_id=v.source_id WHERE 1=CONTAINS(POINT(g.ra,g.dec),CIRCLE(88.0016,32.5332,2.2)) AND g.phot_g_mean_mag<13.6 AND v.derived_primary_ecl_depth>0.15 AND v.frequency BETWEEN 0.2 AND 1.2"
$PY ctrl.py > ctrl.txt;$PY close.py > close.txt;$PY big.py > big.txt;$PY tpl.py > tpl.txt;$PY one.py > one.txt;$PY spec.py > spec.txt
