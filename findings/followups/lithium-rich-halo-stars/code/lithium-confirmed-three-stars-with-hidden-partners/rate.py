"""Share of stars with a Gaia DR4 orbit or a bent path: lithium stars against ordinary pool stars."""
import csv
n=lambda f:sum(1 for _ in csv.DictReader(open(f)));N=sum(n(f'd/b{k}.csv') for k in range(4));o=sum(n(f'd/n{k}.csv') for k in range(4));a=sum(n(f'd/acc_b{k}.csv') for k in range(4));L=n('d/g1.csv')
print(f'ordinary: {N} stars, {o} orbits ({100*o/N:.2f}%), {a} bent paths; lithium: {L} stars, {n("d/g2.csv")} orbit, {n("d/acc_li.csv")} bent; chance of one or more orbits by luck {1-(1-o/N)**L:.2f}')
