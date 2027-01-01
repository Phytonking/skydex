"""How badly each mass fits, for four sets of places: chart data"""
from checks import *
def job(a):
    t,R0=a; d=Data(R0); s=best(R0)[0]; o=[]
    for M in np.arange(1.5,2.61,.05): o.append((M,2*fixed(d,s['p'],M).cost-s['chi2']))
    return t,o
if __name__=='__main__':
    J=[('all',OLD+A),('wide',OLD+rows('F350LP only')),('narrow',OLD+rows('F606W/F814W only')),('paper',KissL)]
    with Pool(4) as p:
        for t,o in p.map(job,J):
            with open(f'p_{t}.csv','w') as f:
                f.write('mass,chi2_above_best\n')
                for M,c in o:
                    if c<40: f.write(f'{M:.2f},{max(c,0):.2f}\n')
            print(t,[(round(M,2),round(c,1)) for M,c in o if c<40])
