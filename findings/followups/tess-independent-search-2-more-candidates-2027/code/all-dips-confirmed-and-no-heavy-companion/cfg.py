"""The two stars: place, sectors, clock and length of the entry. Choose with STAR=a or STAR=b"""
import os
N=os.environ.get('STAR','a'); S=dict(a=dict(tic=403992654,ra=289.2712141,de=26.0984068,sec=(14,40,54,80,81),T0=1686.2023,P=25.1239,dur=7.2/24,R=1.35,M=1.04,halves=(1,42)),b=dict(tic=155169961,ra=346.0558635,de=44.0921267,sec=(16,17,57,83,84),T0=1753.5566,P=36.2604,dur=6.5/24,R=1.40,M=.97,halves=(1,60)))[N]
