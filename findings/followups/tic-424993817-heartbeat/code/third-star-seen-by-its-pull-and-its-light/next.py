"""Expected speed of the pair's centre around the closest approach of December 2026, with the errors of Gaia's orbit."""
from tri import *
import datetime as dt
rng=np.random.default_rng(1);n=3000;g=32.6;T=np.arange(-120,121,10)
c=903.707+3*1161.731;W=np.array([kep(c+T,rng.normal(1161.731,5.159),rng.normal(.7274,.0209),rng.normal(OUT['w'],.135),rng.normal(903.707,3.96),rng.normal(6.,.8)) for _ in range(n)])
print('closest approach +-',np.std([rng.normal(903.707,3.96)+3*rng.normal(0,5.159) for _ in range(n)]))
for k,x in enumerate(T):print((dt.datetime(2017,5,30)+dt.timedelta(days=float(3*1161.731+x))).strftime('%d %b %Y'),np.round(np.percentile(W[:,k],[16,50,84])+g,1))
