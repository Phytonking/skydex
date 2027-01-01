"""Settings for TOI-6618"""
S='6618'; E1={s:1800 for s in range(1,27)}; E1.update({s:600 for s in range(27,56)}); E1.update({s:200 for s in range(56,120)})
C=dict(tic='350432166',gid='4759939772566926592',ra=84.885928,de=-59.005736,P=35.7890963,T0=2997.460352,EXP=E1,half=.62,mask=.215,k=.046,lr=-1.6,U=(.24,.30))
