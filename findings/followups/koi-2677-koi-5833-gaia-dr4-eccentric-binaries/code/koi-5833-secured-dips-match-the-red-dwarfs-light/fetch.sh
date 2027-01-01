#!/bin/bash
# Gaia DR4 (ESA), Kepler light curves (MAST), LAMOST plate tables (VizieR V/164), 2MASS-based star table and spectra, and the entry's APOGEE table
PY=${PY:-python3};mkdir -p d/kep d/pk entry
for g in 2128520920714120192 2131133948754549376;do for t in EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE;do curl -sL -m 90 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $g" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=$t -o d/$t-$g.zip;done;done
for k in 009958387 010850327;do for f in $(curl -s https://archive.stsci.edu/pub/kepler/lightcurves/${k:0:4}/$k/ | grep -o "kplr$k-[0-9]*_llc.fits" | sort -u);do echo https://stpubdata.s3.amazonaws.com/kepler/public/lightcurves/${k:0:4}/$k/$f;done;done | xargs -P8 -n1 sh -c 'curl -s -m 60 "$0" -o d/kep/$(basename $0)'
for b in 249205 347109 350905 351005;do curl -s -m 110 "https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=V/164&-c=286.591236+48.220243&-c.rd=1.6&ObsID=${b}001..${b}250&-out.max=300&-out=ObsID,FiberId,RAJ2000,DEJ2000,snrr,z,e_z" > d/pl$b.txt;done
$PY tap.py field.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,radial_velocity,radial_velocity_error FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(286.591236,48.220243,1.7)) AND radial_velocity_error<2.5"
for i in 23 26 27 38 39 40 41 42 43 44;do curl -s -m 60 https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/pickles/dat_uvk/pickles_uk_$i.fits -o d/pk/$i.fits;done
curl -sL -m 60 https://nexsci.caltech.edu/workshop/2012/keplergo/kepler_response_hires1.txt | iconv -f UTF-16 -t UTF-8 | grep -E "^[0-9]" | tr -d '\r' > kresp.dat
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/apogee_dr17_koi2677_visits.csv -o entry/apogee_dr17_koi2677_visits.csv
