"""Tables and plot files from the printed fits."""
import re,csv
pat=r'^(\d+) P ([\d.]+) phase angle ([\d.]+) turns ([\d.]+) bins (\d+) \| pair chi2 (\d+) k ([\d.]+) a/R1 ([\d.]+) waves ([\d.]+) density (\d+) \(range (\d+)-(\d+), .*touching chi2 (\d+) .*worse by (-?[\d.]+)'
w=csv.writer(open('fits.csv','w'));w.writerow('group,number,orbit_h,phase_angle_deg,turns,bins,chi2_pair,size_ratio,distance_over_radius,waves,density,density_min,density_max,chi2_touching,touching_worse_by'.split(','))
for g,f,o in(('candidate','pair.txt','c_cand.csv'),('ordinary','ctl.txt','c_ctl.csv')):
    h=open(o,'w');h.write('worse_by,density\n')
    for l in open(f):
        m=re.match(pat,l)
        if m:
            v=m.groups();w.writerow([g if v[0]!='6562' else 'Takoyaki',*v])
            if v[0]!='6562':h.write(f'{v[13]},{v[9]}\n')
