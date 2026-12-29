# An exception modulo 39

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-047](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-047)

At $n=5$, $t=7$, there are eight orbits under signs and units.

Here $N=2^5+7=39$. Fold each weight $x$ to $\min(x\bmod39,-x\bmod39)$. Negating an individual weight translates the subset sums and preserves their distinctness. Zero and opposite pairs cause a collision with the empty subset. Therefore the search consists of the $\binom{19}{5}=11628$ increasing tuples drawn from $1,\ldots,19$. For each retained tuple multiply by every unit and choose the lexicographically least sorted folded tuple. Two tuples have the same minimum exactly when equivalent, by composing the transformations.

## A second count of the folded solutions
For each increasing tuple form the full list of $32$ sums, reduce each modulo $39$, and retain it if the sorted list has no adjacent equality. There are $96$ retained tuples. The least folded dilates are

$$
\begin{aligned}
(1,2,4,8,16),\ (1,2,4,8,17),\ (1,2,4,8,18),\\
(1,2,4,9,17),\ (1,2,4,9,18),\ (1,2,4,10,18),\\
(1,2,5,9,18),\ (1,4,9,15,17).
\end{aligned}
$$

Each occurs twelve times in the minimization. Since $\varphi(39)=24$, twelve is the largest possible orbit size after folding. These eight disjoint classes thus account for every retained tuple and give $96\cdot32=3072$ signed sets. This finite dimension cannot satisfy a seven-orbit classification.

~~~python
from collections import Counter
from itertools import combinations
from math import gcd
def representative(v):
    return min(tuple(sorted(min(a*u%39, -a*u%39) for a in v))
               for u in range(1,39) if gcd(u,39)==1)
classes = Counter()
for v in combinations(range(1,20), 5):
    sums = [0]
    for a in v:
        sums += [(s+a)%39 for s in sums]
    if len(set(sums)) == 32:
        classes[representative(v)] += 1
assert sorted(classes.values()) == [12]*8
print(sorted(classes))
~~~

[Source notes and prior work](references.md)
