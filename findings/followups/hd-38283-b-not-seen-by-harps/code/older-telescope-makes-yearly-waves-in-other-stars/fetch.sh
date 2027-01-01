#!/bin/bash
# HARPS spectra (ESO), AAT speeds from the entry's own table, comparison stars of Laliotis et al. 2023 (VizieR)
mkdir -p entry; V=https://vizier.idia.ac.za/viz-bin/asu-tsv
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/hd-38283-b-not-seen-by-harps/aat.csv -o entry/aat.csv
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/hd-38283-b-not-seen-by-harps/harps_nights.csv -o entry/harps_nights.csv
curl -s "https://archive.eso.org/tap_obs/sync" --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" --data-urlencode "QUERY=SELECT dp_id,instrument_name,t_min,t_exptime,snr FROM ivoa.ObsCore WHERE target_name LIKE '%38283%' AND dataproduct_type='spectrum' ORDER BY t_min" -o entry/eso.csv
curl -s "$V?-source=J/AJ/165/176/table3&-out=HD,BJD,RVel,e_RVel,Inst&-out.max=99999" | grep -v '^#' > entry/lal.tsv
curl -s "$V?-source=J/AJ/165/176/table1&-out=HD,Teff,_RA,_DE&-out.max=999" | grep -v '^#' > entry/lal1.tsv
curl -s "$V?-source=J/AJ/165/176/table4&-out=HD,Sig,Per,K,e,Class&-out.max=999" | grep -v '^#' > entry/lal4.tsv
bash dl.sh
