# all clean pairs: own share, brightness difference from single visits, empirical scatter
import sys,json,os; sys.path[:0]=['lib','wgh','hvy']; import aip,csv,math,numpy as np,subprocess; csv.field_size_limit(10**9)
C=json.load(open('hvy/b.json'))['C']; Q=[o for o in C if o['mt']<2.2*o['me'] and o['ef']<.04 and o['sep']<1200]
P=lambda i: next((f'{d}/{i}_EPOCH_ASTROMETRY.csv' for d in('wgh/ep','hvy/ep') if os.path.exists(f'{d}/{i}_EPOCH_ASTROMETRY.csv')),None)
ids=[i for o in Q for i in(o['a'],o['b']) if not P(i)]; print(len(Q),'need',len(ids),flush=True)
for k in range(0,len(ids),180):
    for t in range(3):
        try: f,m=aip.fetch(ids[k:k+180],'EPOCH_ASTROMETRY','hvy/ep'); print(k,len(f),len(m),flush=True); break
        except Exception as e: print('err',str(e)[:120],flush=True)
