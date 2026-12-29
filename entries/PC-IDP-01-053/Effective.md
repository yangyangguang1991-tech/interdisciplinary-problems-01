# Effective prime-shift reduction

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Johnson, Theorem 2](https://zenodo.org/records/24757927)

## An effective cutoff from a prescribed run

Let $p$ be an odd prime and $N=2^n+p$. An admissible list has all its subset sums distinct modulo $N$. Equivalence allows a common unit multiplier and independent sign changes. Brackets denote classes modulo sign. Let $m$ be least with $2^m>100p$, and use Johnson's effective dimension bound $B_p(m)$ from Theorem 2 of the paper on effective odd-shift cutoffs for a signed run of a unit of length $m$. Throughout take
$$
 n\ge\max(4m,B_p(m)).
$$
Then every admissible list has a unique reduced representative with low weights $2^i d_i$ for $0\le i<h$ and ordinary powers $2^i$ for $h\le i<n$. The digits are odd and between one and $p$. If $h>0$, require $d_0\ne p$ and $d_{h-1}\ne1$. This gives an effective classification without a search through arbitrary lattices of relations.

### From a run to odd digits

Fix $m$ with $W=2^m>100p$. Normalize a run of length $m$ to $1,2,\ldots,2^{m-1}$ in doubling order, using signs and a unit. Put $D=2^{n-m}$. The other subset sums are the starts of $D$ disjoint cyclic intervals of length $W$. Two starts separated by $j$ steps in cyclic order differ by $jW+q$ with $0\le q\le p$. After multiplication by $D$ this is $-pj+Dq$ modulo $N$. Comparing with the empty sum therefore puts every centered start in $[-pD,pD]$. Centered starts add as integers for disjoint subsets because $3pD<N$. Negate any weights outside the run necessary to orient their centered values positively. This translates the intervals and the bound still holds in the new orientation.

Let $S$ be the resulting integer sums from the other weights after scaling by $D$. Consecutive starts satisfy $v'=v-p+Dq$ as integers, since the possible discrepancy has modulus smaller than $N$. They traverse every residue modulo $D$ exactly once, as $p$ is odd. Also $S+D\mathbb N_0$ is closed under addition of $p$ since $v+p$ equals the preceding start plus a nonnegative multiple of $D$. At a primitive $2^i$th root for $1\le i\le n-m$, the generating product of $S$ vanishes, forcing one weight of valuation $i-1$. This accounts for all $n-m$ weights.

At each step remove the current odd weight $u$ and divide the others and the period by two. Keep a multiset of nonnegative translations preserving the integer sums enlarged by nonnegative multiples of the period. Initially it consists of $p$. An even translation $x$ gives two copies of $x/2$ on the remaining sums. An odd one gives $(x-u)/2$ and $(x+u)/2$ by applying it to sums respectively without and with $u$. The smaller is nonnegative by applying the translation to zero. The translations still sum to $p$, so at least one is odd and $u\le p$. This proves the digit bound. The scaled run itself now gives the final $m$ ordinary powers.

Remove any leading digit $p$ by multiplying by the inverse of two, since $p/2\equiv-2^{n-1}\bmod N$, and change its sign. Absorb trailing ones into the ordinary tail. The reduced prefix length $h$ is at most $n-m$. With modulus $2^h$, write $b_r$ for the unique prefix sum representing $r$. These exist by the distinct valuations. Necessarily $b_{r+p}\le b_r+p$, since otherwise $b_{r+p}-b_r-p$ is a positive multiple of $2^h$ below $p2^h<2^n$. Adding the complementary tail sum up to $2^n$ to $b_{r+p}$ would give a collision modulo $N$ with $b_r$.

### The conductor bound and uniqueness

Suppose $h\ge2$. The preceding inequality says that the prefix sums enlarged by nonnegative multiples of $2^h$ are closed under addition of $p$. Remove $d_0$ and halve as above. The new sums, enlarged by nonnegative multiples of $L=2^{h-1}$, are closed under addition of both
$$
 A=(p-d_0)/2,\qquad B=(p+d_0)/2.
$$
These are positive coprime integers since $A+B=p$ is prime. Every integer $x\ge C=(A-1)(B-1)$ is a nonnegative combination of $A,B$. Choose $0\le j<A$ with $jB\equiv x\bmod A$. Then $x-jB\ge1-A$ is a multiple of $A$, hence nonnegative. The enlarged sums contain zero and therefore contain every such $x$. The ordinary sums before enlargement are the least members of their residue classes modulo $L$, so each is at most $C+L-1$. The sum of all the remaining prefix weights is at least $2L-1$, since the last digit is odd and exceeds one. Hence
$$
 2^{h-1}=L\le C=\frac{(p-2)^2-d_0^2}{4}
                  \le\frac{(p-1)(p-3)}4 .
$$

The prefix is consequently bounded for fixed $p$. The ordinary tail forms a maximal directed run under folded doubling. Its end doubles to $[p]$, absent by reduction and the distinct valuations. For $h>0$ its start has predecessor $[2^{h-1}]$, absent since the last prefix digit exceeds one. For $h=0$ a predecessor in the tail would give a folded cycle of length at most $n$, already excluded. These comparisons use that the bounded prefix representatives and $p$ are below $N/2$ for large $n$. The tail is longer than half the list, hence is the unique longest run. A folded unit equivalence preserves its length and must send its first item to the corresponding first item. Thus $h$ agrees and the unit is $\pm1$. The bounded prefix entries then agree term by term by their valuations. This proves uniqueness and the asserted stabilizer.

## Verification of the cutoff

The run is supplied by the cited theorem. The bound on $h$ gives $h<2m$, also when $h=0,1$. In particular $p2^h<2^{3m}<N/2$. This verifies the comparison with folded representatives and gives $n-h>n/2$. A folded cycle of length $j\le n$ through a unit is impossible since $0<2^j-1<2^j+1<N$. These estimates justify every large-dimension condition used in the uniqueness step. Before applying the conductor bound, the prefix collision test already has $p2^h\le p2^{n-m}<2^n$.

For completeness a finite classification algorithm lists the finitely many such prefixes and tests whether $b_{r+p}\le b_r+p$ for every residue modulo $2^h$. This test suffices. All integer subset sums are distinct by valuation, and their maximum is less than $2^n+p2^h<2N$. A modular collision would therefore have difference exactly $N$. Writing the sums as a prefix plus a multiple of $2^h$ forces the prefix difference to be at least $p+2^h$, since the largest possible tail difference is $2^n-2^h$. This contradicts the test. Thus the procedure gives precisely the allowed prefixes for every dimension above the cutoff.
