"""Webb's public cubes -> light of ten comets in circles of 0.3 and 1.0 arcseconds (spectra.csv).
The smooth light of the sky is taken off with the empty pointing; where the archive has done so already, this changes nothing.
Needs numpy, astropy and 19 cubes (41 to 64 MB each) from https://stpubdata.s3.amazonaws.com/jwst/public/jwPPPPP/L3/t/oNNN/ in one folder; the names are in CUBES below.
run: python from_cubes.py FOLDER_WITH_CUBES"""
import sys, glob, csv, numpy as np
from astropy.io import fits
CUBES = [  # name, comet pointing, empty pointing beside it
    ('22P', 'jw01252-o001', 'jw01252-o002'), ('3I, August 2025', 'jw05094-o001', 'jw05094-o002'), ('C/2025 K1', 'jw12488-o101', 'jw12488-o002'), ('C/2025 K1, piece D', 'jw12488-o705', 'jw12488-o002'),
    ('238P', 'jw01252-o006', 'jw01252-o007'), ('133P, June 2024', 'jw04250-o002', 'jw04250-o003'), ('133P, October 2024', 'jw05551-o002', 'jw05551-o003'), ('358P', 'jw04250-o005', 'jw04250-o006'),
    ('457P', 'jw05551-o005', 'jw05551-o006'), ('210P', 'jw12499-o002', 'jw12499-o001')]

def cube(folder, name):
    with fits.open(glob.glob(f'{folder}/*{name}*s3d.fits')[0]) as h:
        c = h['SCI'].data.astype(float); c[(h['DQ'].data & 1) != 0] = np.nan; c[h['WMAP'].data == 0] = np.nan
        return c, h['SCI'].header['CRVAL3']+.005*np.arange(len(c))
def circle(I, x, y, rho):
    "light in a circle, pixels at the edge by their share; MJy/sr -> W/m2/Hz"
    yy, xx = np.mgrid[:I.shape[0], :I.shape[1]]; g = (np.arange(7)-3)/7
    s = sum((np.hypot(yy+a-y, xx+b-x) <= rho*10).astype(float) for a in g for b in g)/49
    return np.nansum(I*s)*(.1/206265)**2*1e-20
def nucleus(A, l):
    "brightest spot of the light beside the water band, within 1.5 arcseconds of the middle"
    K = np.nan_to_num((np.nanmean(A[(l > 2.45) & (l < 2.57)], 0)+np.nanmean(A[(l > 2.80) & (l < 2.92)], 0))/2); yy, xx = np.mgrid[:K.shape[0], :K.shape[1]]
    K[np.hypot(yy-(K.shape[0]-1)/2, xx-(K.shape[1]-1)/2) > 15] = 0; j, i = np.unravel_index(K.argmax(), K.shape); m = np.hypot(yy-j, xx-i) < 2.6
    return (K*xx*m).sum()/(K*m).sum(), (K*yy*m).sum()/(K*m).sum()
PLACE = {'C/2025 K1, piece D': (7.2, 26.2, (.3, .5))}     # its core lies at the edge of the field, so its place is given and the second circle is smaller

if __name__ == '__main__':
    d = sys.argv[1]; out = csv.writer(open('spectra.csv', 'w', newline='')); out.writerow(['comet', 'circle_arcsec', 'micrometers', 'light_1e-32_W_per_m2_Hz'])
    for name, on, off in CUBES:
        A, l = cube(d, on); B, _ = cube(d, off); A = A-np.nanmedian(B.reshape(len(B), -1), 1)[:, None, None]; x, y, Q = PLACE.get(name) or (*nucleus(A, l), (.3, 1.0))
        for q in Q:
            for w, a in zip(l, A):
                if 2.30 < w < 4.75: out.writerow([name, q, '%.4f' % w, '%.5g' % (circle(a, x, y, q)*1e32)])
        print(name, 'done')
