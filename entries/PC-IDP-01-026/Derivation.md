# Inverse classification with four holes

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-026](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-026)

Classify folded solutions at shift four up to sign changes and multiplication by one common unit.

**Classification input.** The shift-four orbit classification is [Johnson, Theorem 1](https://zenodo.org/records/24756450), with the extra rank-five case retained. Here is also a terminating construction of the complete set of representatives for each individual rank. It does not rely on the eventual classification.

Project from $N=RM$, with $R$ a power of two and $M=2^k+p$ odd, using the two coordinates modulo $M$ and modulo $R$. For a list of $k+\log_2 R$ items write $c(x)$ for the number of subsets with first coordinate $x$. Let $Y(x)$ be the multiset of their second coordinates. By the Chinese remainder theorem injectivity is equivalent to having no repeat in any $Y(x)$. For an injective list the projected holes have multiplicity
$$
 h(x)=R-c(x)\ge0,\qquad \sum_xh(x)=RM-R2^k=Rp.
$$
If $S$ is the sum of all weights, complementation gives $h(x)=h(S-x)$ and takes $Y(x)$ to $S-Y(x)$ in the complementary row. At $2x=S$ in the odd group the subsets pair without fixed points, so $c(x)$ is even.

Write $M=2^k+1$, and let $R=2^s$. Suppose the $R$ projected holes are a translate of the multiset of subset sums of $s$ letters $T$. The binary list $B=(2^i)_{0\le i<k}$ has all residues except $-1$ as subset sums. The subset sums of the concatenation $(B,T)$ therefore miss a translate of exactly the prescribed multiset from $R$ copies of the group. Consequently they agree up to translation with the projected subset sums of $A$.

Use [Glaudo and Kravitz, Theorem 1.5](https://arxiv.org/abs/2305.11062) on this odd cyclic group. For the multiplicity difference between the two lists, its sum on $x,-x$ is invariant under doubling and its sum on every subgroup is zero. Subtracting the sums for proper divisor orders in increasing order gives zero on every exact order as well. Fold by identifying $x$ with $-x$. On the units every orbit has length $k$ since $2^k=-1$ and no smaller positive exponent gives $\pm1$. The difference of folded multiplicities between $A$ and $T$ is constant on each such orbit, because $B$ contributes one full orbit. It cannot be negative if $s<k$, since then $T$ would have at least $k$ letters. Its total on units is $k$, so a whole orbit occurs in $A$. On every nonunit order the difference has total zero.

Set $R=4$, $p=1$, $n=k+2$. By the parity and symmetry just proved, the centered holes are $\{x,-x,y,-y\}$, a translate of the subset sums of $(x+y,x-y)$. When $k>2$ choose a unit on the resulting forced orbit and rescale to make it one. Change individual signs to orient the orbit as $1,2,\ldots,2^{k-1}$ in the first coordinate. Enumerate every pair in $[0,M-1]^2$ for the two residual projections. For $k\le2$ instead enumerate all $n$ projections. In either case try every label vector in $\{0,1,2,3\}^n$ and retain precisely those passing the row test above.

Recover the unique residues modulo $4M$ from the two coordinates. For each unit multiply the whole list by it, replace every resulting residue $v$ by $\min(v,4M-v)$ and sort. Retain just the least such tuple lexicographically, discarding duplicate tuples. These operations all preserve admissibility, since negating one letter translates the entire subset-sum multiset. Equal minimum tuples imply equivalence by composing the two transformations, and equivalent inputs range over the same candidates. The guaranteed orbit and the unrestricted two residual slots prove exhaustion for $k>2$. For smaller ranks exhaustion is direct.

[Source notes and prior work](references.md)
