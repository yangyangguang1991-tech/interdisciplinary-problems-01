# All exceptional six-element sets modulo 72

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-065](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-065)

Fold every residue $a$ to $\min(a\bmod72,-a\bmod72)$. Negation of a weight translates the set of subset sums and preserves injectivity. No two weights can have the same fold, since a repetition or an opposite pair is forbidden. Excluding zero and the half-modulus leaves the interval $1,\ldots,35$. A list with all weights even cannot give 64 distinct residues among the 36 even ones. Excluding lists with one odd entry thus leaves precisely the lists with at least two odd entries.

Let $T$ denote the bit mask of the subset sums of the current prefix, with bit zero set initially. To add $x$, rotate by $x$ modulo 72. A collision occurs exactly when this rotate meets $T$, since the two halves of the extended list separately remain injective. The following search takes increasing representatives and minimizes over one member of each opposite unit pair. Thus every folded set appears once, and its key is equal to that of another set precisely when the two are equivalent.

~~~python
from collections import Counter
from math import gcd

N = 72
U = [u for u in range(1, N // 2) if gcd(u, N) == 1]
mask = (1 << N) - 1
counts = Counter()

def visit(a=(), T=1):
    if len(a) == 6:
        if sum(x % 2 for x in a) >= 2:
            key = min(tuple(sorted(min(u*x % N, -u*x % N) for x in a))
                      for u in U)
            counts[key] += 1
        return
    for x in range(a[-1] + 1 if a else 1, N // 2):
        shifted = ((T << x) & mask) | (T >> (N-x))
        if not (shifted & T):
            visit(a+(x,), shifted | T)

visit()
assert Counter(counts.values()) == {12: 5, 6: 4, 4: 2}
assert {a for a in counts if counts[a] == 4} == {
    (1,6,12,23,25,27), (1,6,12,23,25,33)}
~~~

The effective unit group has order twelve. Both size-four orbits have stabilizer order three. All orientations are distinct, since the folds are distinct and less than 36. This gives $2^6(5\cdot12+4\cdot6+2\cdot4)=5888$ unordered sets with actual signs. Of these, 512 belong to the two size-four orbits. This finite count puts no restriction on the onset of an eventual formula.

[Local manuscript](proof.md)

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
