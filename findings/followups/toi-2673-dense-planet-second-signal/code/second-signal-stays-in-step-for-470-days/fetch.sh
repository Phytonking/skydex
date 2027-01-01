#!/bin/bash
# the entry's table, 86 HARPS spectra (ESO, 430 MB), TESS cutouts, TESS-SPOC and QLP light curves (MAST)
mkdir -p d/h entry; curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-2673-dense-planet-second-signal/spectra.csv -o entry/spectra.csv
tail -n +2 entry/spectra.csv | cut -d, -f2 | xargs -P 5 -I{} curl -sL -m 300 https://dataportal.eso.org/dataPortal/file/{} -o d/h/{}.fits
(echo dp_id,instrument_name,snr,t_min; tail -n +2 entry/spectra.csv | awk -F, '{printf "%s,HARPS,%s,%.5f\n",$2,$5,$4-2400000.5}') > obs1.csv
bash get.sh q 130.93215 -26.98083 11; T=0000000001018843; U="https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP"
for s in 0008 0034 0035 0061 0062 0088 0089; do curl -sL "$U/qlp/s$s/0000/0000/0101/8843/hlsp_qlp_tess_ffi_s$s-${T}_tess_v01_llc.fits" -o d/q_${s}_1.fits; done
for s in 0008 0034 0035 0061 0062; do curl -sL "$U/tess-spoc/s$s/target/0000/0000/0101/8843/hlsp_tess-spoc_tess_phot_$T-s${s}_tess_v1_lc.fits" -o d/s_$s.fits; done
