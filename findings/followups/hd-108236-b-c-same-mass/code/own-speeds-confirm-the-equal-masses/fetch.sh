#!/bin/bash
# public spectra (ESO archive, about 3 GB) and PFS speeds (Teske et al. 2021, VizieR)
mkdir -p entry d/h d/e
for c in HARPS ESPRESSO; do curl -s "https://archive.eso.org/tap_obs/sync" --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" --data-urlencode "QUERY=SELECT dp_id,instrument_name,t_min,t_exptime,snr FROM ivoa.ObsCore WHERE INTERSECTS(s_region, CIRCLE('ICRS',186.574063,-51.363052,0.01))=1 AND instrument_name='$c' ORDER BY t_min" -o entry/$c.csv; done
curl -s "https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/ApJS/256/33/table4&TOI=1233&-out=TOI,JD,RVel,e_RVel,Inst&-out.max=999" | grep -v '^#' > entry/pfs.tsv
bash dl.sh
