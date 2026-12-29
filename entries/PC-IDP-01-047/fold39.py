"""Independent sorted-sum check for the order-39 folded census."""
from itertools import combinations, product
from collections import Counter
from math import gcd
def canonical(a):
    def lift(u):
        return tuple(sorted(min(u*x%39,(-u*x)%39) for x in a))
    return min(lift(u) for u in range(1,39) if gcd(u,39)==1)
c=Counter()
for a in combinations(range(1,20),5):
    residues=sorted(sum(v for v,j in zip(a,bits) if j)%39 for bits in product(range(2),repeat=5))
    if all(x!=y for x,y in zip(residues,residues[1:])):
        c[canonical(a)]+=1
assert len(c)==8 and set(c.values())=={12}
for k,v in sorted(c.items()):
    print(k,v)
print("Folded sets",sum(c.values()))
